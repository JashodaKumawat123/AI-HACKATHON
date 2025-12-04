"""Map company names to stock symbols (simple lookup + yfinance fallback)."""
from typing import Optional
import csv
import os

def load_local_mapping(path: str):
    if not os.path.exists(path):
        return {}
    import json
    try:
        return json.load(open(path))
    except Exception:
        return {}

def match_company_to_symbol(company: str, mapping: dict) -> Optional[str]:
    # direct lookup
    if company in mapping:
        return mapping[company]
    # basic normalization
    key = company.strip()
    if key in mapping:
        return mapping[key]
    return None
