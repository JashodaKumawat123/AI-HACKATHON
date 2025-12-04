"""Demo runner: small end-to-end pipeline smoke test.

Run this script after installing requirements to exercise the scaffolded components.
"""
import os
import json
from ingestion.ingestion_agent import process_entry
from deduplication.dedupe_agent import DedupeAgent
from ner_extraction.ner_agent import NERAgent
from impact_mapping.impact_agent import ImpactAgent
from graph.workflow import Workflow


def sample_raw_entry():
    return {
        "url": "https://example.com/news/1",
        "title": "Tata Motors announces new electric vehicle model",
        "summary": "Tata Motors unveiled its new electric vehicle expected to launch next year.",
        "published": "2025-12-04",
        "source": "Example News",
    }


def run_demo():
    raw = sample_raw_entry()
    article = process_entry(raw)

    # init agents
    dedupe = DedupeAgent(embed_model="all-mpnet-base-v2", dim=768)
    ner = NERAgent(model_name="en_core_web_sm")
    # add gazetteer from mapping tables if available
    try:
        mapping_path = os.path.join(os.path.dirname(__file__), "..", "ner_extraction", "mapping_tables", "company_sector.json")
        ner.model.add_entity_ruler_from_mapping(mapping_path)
    except Exception:
        pass
    impact = ImpactAgent()

    wf = Workflow(dedupe_agent=dedupe, ner_agent=ner, impact_agent=impact)
    res = wf.process(article)

    print("--- Demo pipeline result ---")
    print(json.dumps(res, indent=2))


if __name__ == "__main__":
    run_demo()
