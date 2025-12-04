"""Evaluation utilities for deduplication.

This file contains placeholder functions to compute precision/recall/F1 and
to run threshold sweeps. Implement with labeled pairs for real evaluations.
"""
from typing import List, Tuple

def precision_recall_f1(tp: int, fp: int, fn: int):
    prec = tp / (tp + fp) if (tp + fp) > 0 else 0.0
    rec = tp / (tp + fn) if (tp + fn) > 0 else 0.0
    f1 = 2 * prec * rec / (prec + rec) if (prec + rec) > 0 else 0.0
    return {"precision": prec, "recall": rec, "f1": f1}
