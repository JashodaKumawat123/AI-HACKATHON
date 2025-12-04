"""LangGraph-style NER agent wrapper."""
from typing import Dict
from .ner_model import NERModel
from .entity_rules import apply_rules
from .formatter import format_entities


class NERAgent:
    def __init__(self, model_name: str = "en_core_web_sm"):
        self.model = NERModel(model_name)

    def process(self, article: Dict) -> Dict:
        text = article.get("text", "")
        ents_ml = self.model.extract(text)
        ents_rules = apply_rules(text)
        ents = ents_ml + ents_rules
        ents = format_entities(ents)
        return {"entities": ents}
