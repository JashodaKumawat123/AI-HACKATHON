"""Query expander: maps company -> sector and adds synonyms (skeleton)."""
from typing import List
import json
import os

def load_company_sector(path: str):
    if not os.path.exists(path):
        return {}
    return json.load(open(path))

def expand_query(q: str, company_sector_map: dict) -> List[str]:
    q_low = q.lower()
    expanded = [q]
    for company, sector in company_sector_map.items():
        if company.lower() in q_low:
            expanded.append(sector)
    return list(dict.fromkeys(expanded))
