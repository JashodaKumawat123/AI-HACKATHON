"""Impact agent that consumes entities and text to produce impact predictions."""
from typing import Dict
from .scoring import compute_impact_score, classify_directness
from .stock_matcher import match_company_to_symbol, load_local_mapping
from .sector_inference import infer_sector_from_entities
import os


class ImpactAgent:
    def __init__(self, company_symbol_map_path: str = None, company_sector_map_path: str = None):
        self.company_symbol_map_path = company_symbol_map_path or os.path.join(os.getcwd(), "ner_extraction", "mapping_tables", "company_sector.json")
        self.company_sector_map_path = company_sector_map_path or self.company_symbol_map_path
        # load maps
        try:
            # company_sector.json is used for both sector and symbol lookup in this simple scaffold
            self.company_sector_map = load_local_mapping(self.company_sector_map_path)
        except Exception:
            self.company_sector_map = {}

    def process(self, article: Dict, entities: list) -> Dict:
        if not entities:
            return {"impacts": []}
        impacts = []
        for e in entities:
            name = e.get("canonical") or e.get("text")
            text = article.get("text", "")
            directness = classify_directness(text)
            # heuristics for event and sentiment
            event_score = 0.6 if directness >= 1.0 else 0.4
            sentiment = 0.0
            score = compute_impact_score(event_score, sentiment, e.get("score") or 0.7)

            # attempt to map to a stock symbol
            symbol = match_company_to_symbol(name, self.company_sector_map)

            # sector inference
            sector_info = infer_sector_from_entities(entities, self.company_sector_map)

            impacts.append({
                "entity": name,
                "symbol": symbol,
                "impact_score": score,
                "directness": directness,
                "sector": sector_info.get("sector"),
                "sector_confidence": sector_info.get("confidence"),
            })

        return {"impacts": impacts}

