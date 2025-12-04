"""Clustering utilities for grouping similar articles (skeleton).

Uses UMAP + HDBSCAN for density-based clustering on embeddings.
"""
import numpy as np
try:
    import umap
    import hdbscan
except Exception:
    umap = None
    hdbscan = None


def cluster_embeddings(embeddings: np.ndarray, min_cluster_size: int = 2):
    if umap is None or hdbscan is None:
        raise RuntimeError("umap-learn and hdbscan are required for clustering")
    reducer = umap.UMAP(n_neighbors=15, n_components=5, metric='cosine')
    emb_reduced = reducer.fit_transform(embeddings)
    clusterer = hdbscan.HDBSCAN(min_cluster_size=min_cluster_size, metric='euclidean')
    labels = clusterer.fit_predict(emb_reduced)
    return labels
