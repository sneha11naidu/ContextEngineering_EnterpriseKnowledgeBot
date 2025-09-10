"""
Core strategy implementations for the four context engineering patterns.
"""
import logging
from typing import Any, Dict, List, Optional
from datetime import datetime
from .base import ContextStrategy, ContextItem, ContextType
logger = logging.getLogger(__name__)

class WriteStrategy(ContextStrategy):
    def __init__(self, memory_backend=None):
        self.memory_backend = memory_backend
    async def execute(self, context: List[ContextItem], **kwargs) -> List[ContextItem]:
        storage_key = kwargs.get("storage_key", "default")
        persistent = kwargs.get("persistent", False)
        stored_items = []
        for item in context:
            key = f"{'persistent' if persistent else 'session'}_{storage_key}_{item.context_type.value}_{datetime.now().isoformat()}"
            if self.memory_backend:
                try:
                    await self.memory_backend.store(key, item)
                    ref_item = ContextItem(
                        content=f"Reference to stored context: {key}",
                        context_type=ContextType.MEMORY,
                        metadata={"reference_key": key, "original_type": item.context_type.value, "storage_type": "persistent" if persistent else "session"}
                    )
                    stored_items.append(ref_item)
                except Exception as e:
                    logger.error("Failed to store context item: %s", str(e))
            else:
                item.metadata["should_persist"] = persistent
                item.metadata["storage_key"] = storage_key
                stored_items.append(item)
        logger.info("Write strategy processed %d items", len(stored_items))
        return stored_items
    def get_name(self) -> str:
        return "write"

class SelectStrategy(ContextStrategy):
    def __init__(self, retriever_backend=None, memory_backend=None):
        self.retriever_backend = retriever_backend
        self.memory_backend = memory_backend
    async def execute(self, context: List[ContextItem], **kwargs) -> List[ContextItem]:
        query = kwargs.get("query", "")
        max_items = kwargs.get("max_items", 10)
        context_types = kwargs.get("context_types", [])
        selected_items = []
        selected_items.extend(context)
        if self.retriever_backend and query:
            for context_type in (context_types or [ContextType.KNOWLEDGE]):
                try:
                    retrieved = await self.retriever_backend.retrieve(query, context_type, limit=max_items)
                    selected_items.extend(retrieved)
                except Exception as e:
                    logger.error("Retrieval failed for type %s: %s", context_type, str(e))
        if self.memory_backend and query:
            try:
                memory_results = await self.memory_backend.search(query, limit=5)
                for result in memory_results:
                    if isinstance(result.get("value"), ContextItem):
                        selected_items.append(result["value"])
            except Exception as e:
                logger.error("Memory search failed: %s", str(e))
        selected_items = self._apply_selection_criteria(selected_items, **kwargs)
        if len(selected_items) > max_items:
            selected_items = selected_items[:max_items]
        logger.info("Select strategy retrieved %d items for query: %s", len(selected_items), query[:50])
        return selected_items
    def _apply_selection_criteria(self, items: List[ContextItem], **kwargs) -> List[ContextItem]:
        allowed_types = kwargs.get("allowed_types", [])
        if allowed_types:
            items = [item for item in items if item.context_type in allowed_types]
        items.sort(key=lambda x: (-x.priority, -(x.timestamp or 0)))
        return items
    def get_name(self) -> str:
        return "select"

class CompressStrategy(ContextStrategy):
    def __init__(self, compressor_backend=None):
        self.compressor_backend = compressor_backend
    async def execute(self, context: List[ContextItem], **kwargs) -> List[ContextItem]:
        target_tokens = kwargs.get("target_tokens", 1000)
        preserve_types = kwargs.get("preserve_types", [ContextType.INSTRUCTIONS])
        preserved_items = [item for item in context if item.context_type in preserve_types]
        compressible_items = [item for item in context if item.context_type not in preserve_types]
        preserved_tokens = sum(self._estimate_tokens(item) for item in preserved_items)
        remaining_tokens = max(0, target_tokens - preserved_tokens)
        if self.compressor_backend and remaining_tokens > 0:
            try:
                compressed_items = await self.compressor_backend.compress(compressible_items, remaining_tokens)
            except Exception as e:
                logger.error("Compression backend failed: %s", str(e))
                compressed_items = self._simple_compression(compressible_items, remaining_tokens)
        else:
            compressed_items = self._simple_compression(compressible_items, remaining_tokens)
        result = preserved_items + compressed_items
        return result
    def _simple_compression(self, items: List[ContextItem], target_tokens: int) -> List[ContextItem]:
        items.sort(key=lambda x: -x.priority)
        compressed = []
        current_tokens = 0
        for item in items:
            item_tokens = self._estimate_tokens(item)
            if current_tokens + item_tokens <= target_tokens:
                compressed.append(item)
                current_tokens += item_tokens
        return compressed
    def _estimate_tokens(self, item: ContextItem) -> int:
        if item.tokens:
            return item.tokens
        content_str = str(item.content)
        return len(content_str) // 4
    def get_name(self) -> str:
        return "compress"

class IsolateStrategy(ContextStrategy):
    def __init__(self):
        pass
    async def execute(self, context: List[ContextItem], **kwargs) -> List[ContextItem]:
        isolation_type = kwargs.get("isolation_type", "agent_based")
        agent_configs = kwargs.get("agent_configs", {})
        if isolation_type == "agent_based":
            return await self._isolate_by_agent(context, agent_configs)
        else:
            return context
    async def _isolate_by_agent(self, context: List[ContextItem], agent_configs: Dict[str, Dict]) -> List[ContextItem]:
        isolated_contexts = {}
        for agent_id, config in agent_configs.items():
            agent_context = []
            allowed_types = config.get("allowed_types", [])
            capabilities = config.get("capabilities", [])
            for item in context:
                if self._is_relevant_for_agent(item, allowed_types, capabilities):
                    isolated_item = ContextItem(
                        content=item.content,
                        context_type=item.context_type,
                        priority=item.priority,
                        metadata={**item.metadata, "isolated_for": agent_id, "isolation_method": "agent_based"}
                    )
                    agent_context.append(isolated_item)
            isolated_contexts[agent_id] = agent_context
        result = []
        for agent_id, agent_context in isolated_contexts.items():
            result.extend(agent_context)
        logger.info("Isolated context for %d agents", len(agent_configs))
        return result
    def _is_relevant_for_agent(self, item: ContextItem, allowed_types: List[ContextType], capabilities: List[str]) -> bool:
        if allowed_types and item.context_type not in allowed_types:
            return False
        if capabilities:
            content_str = str(item.content).lower()
            return any(capability.lower() in content_str for capability in capabilities)
        return True
    def get_name(self) -> str:
        return "isolate"
