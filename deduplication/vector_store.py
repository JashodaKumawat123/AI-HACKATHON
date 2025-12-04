"""Simple FAISS-backed vector store adapter (minimal)."""
import os
import numpy as np
try:
    import faiss
except Exception:
    faiss = None

class VectorStore:
    def __init__(self, dim: int, index_path: str = None):
        self.dim = dim
        self.index_path = index_path
        self.index = None
        self.id_map = []  # parallel list of ids

    def save(self):
        """Persist FAISS index and id_map to disk if index_path is provided."""
        if not self.index_path:
            return
        base = self.index_path
        try:
            faiss.write_index(self.index, base)
            import json
            json.dump(self.id_map, open(base + '.ids.json', 'w'))
        except Exception:
            pass

    def load(self):
        """Load FAISS index and id_map from disk."""
        if not self.index_path:
            return
        base = self.index_path
        if os.path.exists(base):
            try:
                self.index = faiss.read_index(base)
                import json
                ids_file = base + '.ids.json'
                if os.path.exists(ids_file):
                    self.id_map = json.load(open(ids_file))
            except Exception:
                # fallback to init
                self.init_index()
        else:
            self.init_index()

    def init_index(self):
        if faiss is None:
            raise RuntimeError("faiss not installed")
        # use inner-product on normalized vectors (cosine)
        self.index = faiss.IndexFlatIP(self.dim)

    def upsert(self, ids, vectors):
        if self.index is None:
            self.init_index()
        vecs = np.asarray(vectors).astype('float32')
        # ensure vectors are normalized
        norms = np.linalg.norm(vecs, axis=1, keepdims=True)
        norms[norms == 0] = 1.0
        vecs = vecs / norms
        self.index.add(vecs)
        self.id_map.extend(ids)
        # attempt to save
        try:
            self.save()
        except Exception:
            pass

    def query(self, vector, k=5):
        if self.index is None:
            return []
        v = np.asarray([vector]).astype('float32')
        # normalize
        norm = np.linalg.norm(v, axis=1, keepdims=True)
        norm[norm == 0] = 1.0
        v = v / norm
        D, I = self.index.search(v, k)
        results = []
        for score, idx in zip(D[0], I[0]):
            if idx < 0 or idx >= len(self.id_map):
                continue
            results.append({"id": self.id_map[idx], "score": float(score)})
        return results
