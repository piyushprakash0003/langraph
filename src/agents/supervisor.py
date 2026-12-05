from ..state import AgentState

def supervisor(state: AgentState) -> AgentState:
    # Simple, explainable routing: every question goes through RAG.
    # Extend here (e.g. chit-chat -> direct answer) as the project grows.
    return {**state, "route": "retrieve", "review_count": state.get("review_count", 0)}
