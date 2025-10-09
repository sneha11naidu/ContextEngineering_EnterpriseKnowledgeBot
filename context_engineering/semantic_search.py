from sentence_transformers import SentenceTransformer
import faiss
import numpy as np

class SemanticSearch:
    def __init__(self, model_name='all-MiniLM-L6-v2'):
        self.model = SentenceTransformer(model_name)
        self.index = None
        self.text_chunks = []
        self.embeddings = None

    def add_chunks(self, chunks):
        self.text_chunks.extend(chunks)
        chunk_embeddings = self.model.encode(chunks, convert_to_numpy=True)
        if self.embeddings is None:
            self.embeddings = chunk_embeddings
        else:
            self.embeddings = np.vstack([self.embeddings, chunk_embeddings])
        if self.index is None:
            self.index = faiss.IndexFlatL2(self.embeddings.shape[1])
        self.index.add(chunk_embeddings)

    def search(self, query, top_k=3):
        # Expand query with related terms for better matching
        expanded_query = f"{query} internship experience work job position role"
        query_vec = self.model.encode([expanded_query], convert_to_numpy=True)
        D, I = self.index.search(query_vec, top_k)
        return [self.text_chunks[i] for i in I[0]]
