"""Registry for agents used in workflows (skeleton)."""
AGENTS = {}

def register(name: str, agent):
    AGENTS[name] = agent

def get(name: str):
    return AGENTS.get(name)
