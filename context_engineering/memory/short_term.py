"""
ShortTermMemory backend for context engineering framework.
Stores recent context items in memory.
"""
from ..core.base import MemoryBackend, ContextItem, ContextType
from typing import List, Any, Dict, Optional

class ShortTermMemory(MemoryBackend):
    def __init__(self, max_items: int = 50):
        self.max_items = max_items
        self.items: List[ContextItem] = []

    def write(self, item: ContextItem):
        self.items.append(item)
        if len(self.items) > self.max_items:
            self.items.pop(0)

    def add(self, item: ContextItem):
        self.write(item)

    def select(self, **kwargs) -> List[ContextItem]:
        # Return all items (or filter by kwargs if needed)
        return self.items[-self.max_items:]

    def clear(self):
        self.items.clear()

    # Required abstract methods from MemoryBackend
    async def store(self, key: str, value: Any, metadata: Optional[Dict] = None) -> bool:
        self.write(ContextItem(content=value, context_type=ContextType.MEMORY, metadata=metadata))
        return True

    async def retrieve(self, key: str) -> Optional[Any]:
        # Dummy: return the last item
        return self.items[-1] if self.items else None

    async def search(self, query: str, limit: int = 10) -> List[Dict[str, Any]]:
        # Dummy: return all items as dicts
        return [item.__dict__ for item in self.items][:limit]

    async def delete(self, key: str) -> bool:
        # Dummy: clear all items
        self.clear()
        return True
