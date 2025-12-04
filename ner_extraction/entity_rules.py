"""Additional regex and gazetteer rules for financial entities (skeleton)."""
import re

COMPANY_PATTERNS = [re.compile(r"\b[A-Z][a-zA-Z0-9&\.\-]{2,}\s+(?:Inc|Ltd|LLC|Corporation|Corp)\b")]

def apply_rules(text: str):
    matches = []
    for p in COMPANY_PATTERNS:
        for m in p.finditer(text):
            matches.append({"text": m.group(0), "label": "ORG", "start": m.start(), "end": m.end()})
    return matches
