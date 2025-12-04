"""Normalization and formatting utilities for extracted entities."""
from typing import List, Dict

def normalize_entity(ent: Dict) -> Dict:
    # simple lowercase canonicalization as placeholder
    ent_text = ent.get("text")
    ent["canonical"] = ent_text.strip()
    return ent

def format_entities(ents: List[Dict]) -> List[Dict]:
    return [normalize_entity(e) for e in ents]
