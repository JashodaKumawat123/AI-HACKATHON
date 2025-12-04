"""Impact scoring utilities for mapping article -> impact on company/sector."""
from typing import List, Dict
import math

def sigmoid(x):
    return 1 / (1 + math.exp(-x))

def compute_impact_score(event_score: float, sentiment: float, entity_conf: float) -> float:
    # Weighted logistic combination
    x = 1.5 * event_score + 1.0 * sentiment + 1.0 * entity_conf
    return float(sigmoid(x))

def classify_directness(event_text: str) -> float:
    # simple rules: high-impact verbs
    high = ["acquir", "merge", "bankrupt", "injur", "lawsuit", "suing"]
    for h in high:
        if h in event_text.lower():
            return 1.0
    return 0.5
