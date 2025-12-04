"""Minimal spaCy-based NER wrapper (skeleton)."""
from typing import List, Dict

try:
    import spacy
except Exception:
    spacy = None


class NERModel:
    def __init__(self, model_name: str = "en_core_web_sm"):
        self.model_name = model_name
        self.nlp = None
        self._ruler_added = False

    def load(self):
        if spacy is None:
            raise RuntimeError("spacy not installed")
        try:
            self.nlp = spacy.load(self.model_name)
        except Exception:
            # fallback to blank
            self.nlp = spacy.blank("en")

    def add_entity_ruler_from_mapping(self, mapping_path: str):
        """Load simple company gazetteer from a JSON mapping and add EntityRuler patterns."""
        if self.nlp is None:
            self.load()
        try:
            import json, os
            if not os.path.exists(mapping_path):
                return
            data = json.load(open(mapping_path))
            patterns = []
            for name in data.keys():
                patterns.append({"label": "ORG", "pattern": name})
            try:
                from spacy.pipeline import EntityRuler
                ruler = EntityRuler(self.nlp, overwrite_ents=False)
                ruler.add_patterns(patterns)
                self.nlp.add_pipe(ruler, name="entity_ruler", before="ner")
                self._ruler_added = True
            except Exception:
                # spaCy older/newer API fallback
                pass
        except Exception:
            return

    def extract(self, text: str) -> List[Dict]:
        if self.nlp is None:
            self.load()
        doc = self.nlp(text)
        ents = []
        for e in doc.ents:
            ents.append({"text": e.text, "label": e.label_, "start": e.start_char, "end": e.end_char, "score": None})
        return ents
