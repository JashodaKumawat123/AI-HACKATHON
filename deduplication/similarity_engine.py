"""Scoring logic for deduplication using cosine similarity and token overlap."""
from typing import Dict
import numpy as np

def cosine_sim(a: np.ndarray, b: np.ndarray) -> float:
    a = a / np.linalg.norm(a)
    b = b / np.linalg.norm(b)
    return float(np.dot(a, b))

def combined_score(emb_sim: float, token_overlap: float, w_emb: float = 0.8, w_lex: float = 0.2) -> float:
    return w_emb * emb_sim + w_lex * token_overlap

def is_duplicate(candidate_score: float, threshold: float = 0.92) -> bool:
    return candidate_score >= threshold
