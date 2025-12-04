"""Simple semantic search that uses the same embedding model and vector store."""
from typing import List
from deduplication.embedder import Embedder
from deduplication.vector_store import VectorStore
import os

_DEFAULT_INDEX = os.getenv("VECTOR_INDEX_PATH", os.path.join(os.getcwd(), "data", "faiss.index"))


class SemanticSearch:
    def __init__(self, embed_model: str = "all-mpnet-base-v2", dim: int = 768, index_path: str = None):
        self.embedder = Embedder(embed_model)
        try:
            self.embedder.load()
        except Exception:
            pass

        index_path = index_path or os.getenv("VECTOR_INDEX_PATH") or _DEFAULT_INDEX
        try:
            os.makedirs(os.path.dirname(index_path), exist_ok=True)
        except Exception:
            pass

        self.store = VectorStore(dim=dim, index_path=index_path)
        try:
            self.store.load()
        except Exception:
            try:
                self.store.init_index()
            except Exception:
                pass

    def query(self, q: str, k: int = 10):
        emb = self.embedder.encode([q])[0]
        return self.store.query(emb, k=k)
