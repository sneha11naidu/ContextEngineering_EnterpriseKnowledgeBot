"""
Integration API for Context Engineering Framework
Provides a simple interface for LLM apps.
"""
from .memory.short_term import ShortTermMemory
from .memory.long_term import LongTermMemory
from .memory.rag import RAGMemory
from .utils.chunking import DocumentChunker, EmbeddingGenerator
from .core.context_manager import ContextManager

class ContextEngineeringFramework:
    def __init__(self):
        self.short_term = ShortTermMemory()
        self.long_term = LongTermMemory()
        self.rag = RAGMemory()
        self.chunker = DocumentChunker()
        self.embedder = EmbeddingGenerator()
        self.context_manager = ContextManager()
    def add_interaction(self, interaction):
        self.short_term.add(interaction)

    def add_fact(self, fact):
        self.long_term.add(fact)

    def add_document(self, text):
        chunks = self.chunker.chunk(text)
        for chunk in chunks:
            embedding = self.embedder.embed(chunk)
            self.rag.add_chunk({'text': chunk, 'embedding': embedding})

    def get_context(self, query: str):
        rag_chunks = self.rag.retrieve(query)
        context = self.context_manager.assemble_context(
            self.short_term.get(), self.long_term.get(), rag_chunks
        )
        return context

