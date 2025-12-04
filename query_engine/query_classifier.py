"""Query classifier stub: classifies query into company/sector/regulator/theme."""
from typing import Dict

def classify_query(q: str) -> Dict:
    q = q.lower()
    if "$" in q or "stock" in q or "ticker" in q:
        return {"type": "company"}
    if "sector" in q or "industry" in q:
        return {"type": "sector"}
    return {"type": "general"}
