"""Wrapper over sentence-transformers to produce embeddings."""
from typing import List
import numpy as np

try:
    from sentence_transformers import SentenceTransformer
except Exception:
    SentenceTransformer = None


class Embedder:
    def __init__(self, model_name: str = "all-mpnet-base-v2", device: str = "cpu"):
        self.model_name = model_name
        self.device = device
        self.model = None

    def load(self):
        if SentenceTransformer is None:
            raise RuntimeError("sentence-transformers not installed")
        self.model = SentenceTransformer(self.model_name, device=self.device)

    def encode(self, texts: List[str], batch_size: int = 16) -> np.ndarray:
        if self.model is None:
            self.load()
        vecs = self.model.encode(texts, batch_size=batch_size, show_progress_bar=False)
        arr = np.asarray(vecs).astype('float32')
        # normalize to unit vectors for inner-product = cosine similarity
        norms = np.linalg.norm(arr, axis=1, keepdims=True)
        norms[norms == 0] = 1.0
        arr = arr / norms
        return arr
