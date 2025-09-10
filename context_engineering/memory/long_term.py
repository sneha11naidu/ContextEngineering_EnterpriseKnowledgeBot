"""
LongTermMemory backend for context engineering framework.
Stores persistent context items (e.g., in a database or file).
"""
from ..core.base import MemoryBackend, ContextItem, ContextType
from typing import List, Any, Dict, Optional

class LongTermMemory(MemoryBackend):
    def __init__(self):
        self.items: List[ContextItem] = []

    def write(self, item: ContextItem):
        self.items.append(item)
        # In a real implementation, persist to disk or database

    def add(self, item: ContextItem):
        self.write(item)

    def select(self, **kwargs) -> List[ContextItem]:
        # Return all items (or filter by kwargs if needed)
        return self.items

    def clear(self):
        self.items.clear()
        # In a real implementation, clear persistent storage

    # Required abstract methods from MemoryBackend
    async def store(self, key: str, value: Any, metadata: Optional[Dict] = None) -> bool:
        self.write(ContextItem(content=value, context_type=ContextType.KNOWLEDGE, metadata=metadata))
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
