"""
Base classes and interfaces for context engineering framework.
"""
from abc import ABC, abstractmethod
from typing import Any, Dict, List, Optional, Union
from dataclasses import dataclass
from enum import Enum
import logging

logger = logging.getLogger(__name__)

class ContextType(Enum):
    INSTRUCTIONS = "instructions"
    KNOWLEDGE = "knowledge"
    MEMORY = "memory"
    TOOLS = "tools"
    STATE = "state"
    FEEDBACK = "feedback"

@dataclass
class ContextItem:
    content: Union[str, Dict[str, Any]]
    context_type: ContextType
    priority: int = 0
    metadata: Optional[Dict[str, Any]] = None
    tokens: Optional[int] = None
    timestamp: Optional[float] = None
    source: Optional[str] = None
    def __post_init__(self):
        if self.metadata is None:
            self.metadata = {}
        if self.timestamp is None:
            import time
            self.timestamp = time.time()

class ContextStrategy(ABC):
    @abstractmethod
    async def execute(self, context: List[ContextItem], **kwargs) -> List[ContextItem]:
        pass
    @abstractmethod
    def get_name(self) -> str:
        pass
    def get_description(self) -> str:
        return f"{self.get_name()} context strategy"

class MemoryBackend(ABC):
    @abstractmethod
    async def store(self, key: str, value: Any, metadata: Optional[Dict] = None) -> bool:
        pass
    @abstractmethod
    async def retrieve(self, key: str) -> Optional[Any]:
        pass
    @abstractmethod
    async def search(self, query: str, limit: int = 10) -> List[Dict[str, Any]]:
        pass
    @abstractmethod
    async def delete(self, key: str) -> bool:
        pass

class RetrieverBackend(ABC):
    @abstractmethod
    async def retrieve(self, query: str, context_type: ContextType, limit: int = 10) -> List[ContextItem]:
        pass
    @abstractmethod
    async def add_documents(self, documents: List[Dict[str, Any]]) -> bool:
        pass

class CompressorBackend(ABC):
    @abstractmethod
    async def compress(self, context: List[ContextItem], target_tokens: int) -> List[ContextItem]:
        pass
    @abstractmethod
    def estimate_tokens(self, content: str) -> int:
        pass

class AgentInterface(ABC):
    @abstractmethod
    async def process(self, task: str, context: List[ContextItem]) -> Dict[str, Any]:
        pass
    @abstractmethod
    def get_capabilities(self) -> List[str]:
        pass
    @abstractmethod
    def get_name(self) -> str:
        pass

class ContextEngineConfig:
    def __init__(self,
                 max_context_tokens: int = 8000,
                 memory_backend: str = "local",
                 retriever_backend: str = "semantic",
                 compressor_backend: str = "hierarchical",
                 enable_monitoring: bool = True,
                 log_level: str = "INFO"):
        self.max_context_tokens = max_context_tokens
        self.memory_backend = memory_backend
        self.retriever_backend = retriever_backend
        self.compressor_backend = compressor_backend
        self.enable_monitoring = enable_monitoring
        self.log_level = log_level
        logging.basicConfig(
            level=getattr(logging, log_level),
            format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
        )

class ContextException(Exception):
    pass
class ContextOverflowException(ContextException):
    pass
class ContextRetrievalException(ContextException):
    pass
class ContextCompressionException(ContextException):
    pass
