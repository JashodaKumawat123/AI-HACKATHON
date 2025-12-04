"""Simple workflow orchestrator for the pipeline.

This orchestrator runs a linear pipeline: ingest -> dedupe -> ner -> impact.
It accepts agent instances and a single article dict and returns a result dict.
"""
from typing import Dict
from .state import PipelineState


class Workflow:
    def __init__(self, dedupe_agent=None, ner_agent=None, impact_agent=None):
        self.dedupe_agent = dedupe_agent
        self.ner_agent = ner_agent
        self.impact_agent = impact_agent

    def process(self, article: Dict) -> Dict:
        state = PipelineState()
        state["raw"] = article

        # Dedupe
        if self.dedupe_agent:
            dedupe_res = self.dedupe_agent.process(article)
            state["dedupe"] = dedupe_res
            if dedupe_res.get("duplicate"):
                state["status"] = "duplicate"
                return state

        # NER
        if self.ner_agent:
            ner_res = self.ner_agent.process(article)
            state["ner"] = ner_res

        # Impact
        if self.impact_agent:
            impacts = self.impact_agent.process(article, state.get("ner", {}).get("entities", []))
            state["impact"] = impacts

        state["status"] = "processed"
        return state
"""Simple orchestrator for pipeline steps.

This is a minimal, synchronous DAG runner for demo and testing.
"""
from typing import Callable, Dict, Any


class Workflow:
    def __init__(self):
        self.steps = []

    def add_step(self, name: str, func: Callable[[Dict[str, Any]], Dict[str, Any]]):
        self.steps.append((name, func))

    def run(self, initial_state: Dict[str, Any]):
        state = initial_state
        for name, func in self.steps:
            state = func(state)
        return state
