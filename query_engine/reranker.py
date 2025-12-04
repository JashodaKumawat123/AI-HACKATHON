"""Reranker stub using placeholder scoring (prefer recency + impact)."""
from typing import List, Dict

def rerank(candidates: List[Dict], query: str = None) -> List[Dict]:
    """Rerank candidates using a cross-encoder if available.

    Candidates are expected to be dicts containing at least `id` and `text`.
    If a CrossEncoder is not available, return the input order.
    """
    try:
        from sentence_transformers import CrossEncoder
    except Exception:
        return candidates

    texts = []
    ids = []
    for c in candidates:
        txt = c.get("text") or c.get("snippet") or ""
        texts.append((query or "", txt))
        ids.append(c.get("id"))

    try:
        model = CrossEncoder('cross-encoder/ms-marco-MiniLM-L-6-v2')
        scores = model.predict(texts)
        ranked = sorted(zip(ids, candidates, scores), key=lambda x: x[2], reverse=True)
        return [c for (_id, c, _s) in ranked]
    except Exception:
        return candidates
