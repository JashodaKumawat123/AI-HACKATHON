"""Skeleton dedupe agent that uses Embedder + VectorStore + similarity heuristics."""
from typing import Dict, Any
from .embedder import Embedder
from .vector_store import VectorStore
from .similarity_engine import combined_score, is_duplicate
import numpy as np
import os

_DEFAULT_INDEX = os.getenv("VECTOR_INDEX_PATH", os.path.join(os.getcwd(), "data", "faiss.index"))


class DedupeAgent:
    def __init__(self, embed_model: str = "all-mpnet-base-v2", dim: int = 768, index_path: str = None):
        self.embedder = Embedder(embed_model)
        # preload model
        try:
            self.embedder.load()
        except Exception:
            pass

        # allow env-configured index path
        index_path = index_path or os.getenv("VECTOR_INDEX_PATH") or _DEFAULT_INDEX
        # ensure directory exists
        try:
            os.makedirs(os.path.dirname(index_path), exist_ok=True)
        except Exception:
            pass

        self.store = VectorStore(dim=dim, index_path=index_path)
        # attempt to load existing index
        try:
            self.store.load()
        except Exception:
            # if load fails, ensure index is initialized
            try:
                self.store.init_index()
            except Exception:
                pass

    def process(self, article: Dict[str, Any]):
        text = article.get("text") or article.get("summary") or article.get("title")
        emb = self.embedder.encode([text])[0]
        # query store
        results = self.store.query(emb, k=5)
        # naive approach: compute combined score using cosine
        for r in results:
            sim = float(r.get("score", 0.0))
            # token overlap heuristic (placeholder)
            token_overlap = 0.0
            final = combined_score(sim, token_overlap)
            if is_duplicate(final):
                return {"duplicate": True, "match_id": r.get("id"), "score": final}

        # otherwise create new vector entry
        new_id = article.get("url") or article.get("id")
        self.store.upsert([new_id], [emb.astype('float32')])
        return {"duplicate": False, "id": new_id}
