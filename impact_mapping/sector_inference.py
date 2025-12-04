"""Infer sector-level impact when company-level mapping is missing."""
from typing import List, Dict

def infer_sector_from_entities(entities: List[Dict], company_sector_map: Dict) -> Dict:
    """Return inferred sector and confidence based on entities present.

    Simple heuristic: count occurrences of companies mapped to sectors; if none, look for sector keywords in entities.
    """
    sector_counts = {}
    for e in entities:
        txt = (e.get("canonical") or e.get("text") or "").strip()
        if not txt:
            continue
        if txt in company_sector_map:
            sec = company_sector_map[txt]
            sector_counts[sec] = sector_counts.get(sec, 0) + 1

    if sector_counts:
        # pick top sector
        top_sector = max(sector_counts.items(), key=lambda x: x[1])[0]
        # confidence proportional to relative count (simple)
        total = sum(sector_counts.values())
        confidence = min(0.9, 0.5 + (sector_counts[top_sector] / total) * 0.5)
        return {"sector": top_sector, "confidence": confidence}

    # fallback: check entity labels for sector-like tokens
    sector_keywords = ["bank", "finance", "automotive", "oil", "energy", "pharma", "technology", "it"]
    for e in entities:
        txt = (e.get("text") or "").lower()
        for k in sector_keywords:
            if k in txt:
                return {"sector": k.capitalize(), "confidence": 0.6}

    return {"sector": None, "confidence": 0.0}
