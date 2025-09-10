"""
Main Context Manager - orchestrates all context engineering strategies.
"""
import logging
from typing import Any, Dict, List, Optional
from .base import (
    ContextItem, ContextType, ContextStrategy, MemoryBackend, 
    RetrieverBackend, CompressorBackend, ContextEngineConfig,
    ContextException, ContextOverflowException
)
logger = logging.getLogger(__name__)

class ContextManager:
    def __init__(self, config: Optional[ContextEngineConfig] = None):
        self.config = config or ContextEngineConfig()
        self.strategies: Dict[str, ContextStrategy] = {}
        self.memory_backend: Optional[MemoryBackend] = None
        self.retriever_backend: Optional[RetrieverBackend] = None
        self.compressor_backend: Optional[CompressorBackend] = None
        self.current_context: List[ContextItem] = []
        self.context_history: List[List[ContextItem]] = []
        self.token_usage: Dict[str, int] = {"total": 0, "current": 0}
        self.metrics = {
            "operations_count": 0,
            "compression_ratio": 0.0,
            "retrieval_accuracy": 0.0,
            "memory_hits": 0,
            "memory_misses": 0,
        }
        logger.info("ContextManager initialized with config: %s", self.config.__dict__)
    def register_strategy(self, strategy: ContextStrategy) -> None:
        name = strategy.get_name()
        self.strategies[name] = strategy
        logger.info("Registered strategy: %s", name)
    def set_memory_backend(self, backend: MemoryBackend) -> None:
        self.memory_backend = backend
        logger.info("Set memory backend: %s", type(backend).__name__)
    def set_retriever_backend(self, backend: RetrieverBackend) -> None:
        self.retriever_backend = backend
        logger.info("Set retriever backend: %s", type(backend).__name__)
    def set_compressor_backend(self, backend: CompressorBackend) -> None:
        self.compressor_backend = backend
        logger.info("Set compressor backend: %s", type(backend).__name__)
    def update_current_context(self, new_items: List[ContextItem]) -> None:
        if self.current_context:
            self.context_history.append(self.current_context.copy())
        self.current_context = new_items
        self.token_usage["current"] = sum(item.tokens or 0 for item in new_items)
        logger.info("Updated current context with %d items (%d tokens)", 
                   len(new_items), self.token_usage["current"])
    def get_context_summary(self) -> Dict[str, Any]:
        return {
            "current_items": len(self.current_context),
            "current_tokens": self.token_usage["current"],
            "max_tokens": self.config.max_context_tokens,
            "utilization": (self.token_usage["current"] / self.config.max_context_tokens) * 100,
            "history_length": len(self.context_history),
            "metrics": self.metrics.copy()
        }
