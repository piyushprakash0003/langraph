from .state import AgentState
from .agents.supervisor import supervisor
from .agents.retriever import retriever
from .agents.researcher import researcher
from .agents.writer import writer
from .agents.reviewer import reviewer, route_after_review
from .agents.verifier import verifier

def build_graph():
    try:
        from langgraph.graph import StateGraph, END
        g = StateGraph(AgentState)
        g.add_node("supervisor", supervisor)
        g.add_node("retriever", retriever)
        g.add_node("researcher", researcher)
        g.add_node("writer", writer)
        g.add_node("reviewer", reviewer)
        g.add_node("verifier", verifier)
        g.set_entry_point("supervisor")
        g.add_edge("supervisor", "retriever")
        g.add_edge("retriever", "researcher")
        g.add_edge("researcher", "writer")
        g.add_edge("writer", "reviewer")
        g.add_conditional_edges("reviewer", route_after_review,
                                {"rewrite": "writer", "end": "verifier"})
        g.add_edge("verifier", END)
        return g.compile()
    except ImportError:
        return _FallbackGraph()

class _FallbackGraph:
    """Runs the same agents in order if langgraph is not installed yet."""
    def invoke(self, state):
        for fn in (supervisor, retriever, researcher, writer, reviewer):
            state = fn(state)
            if fn is reviewer and route_after_review(state) == "rewrite":
                state = writer(state); state = reviewer(state)
        return verifier(state)

_graph = None
def run(question: str) -> dict:
    global _graph
    if _graph is None:
        _graph = build_graph()
    return _graph.invoke({"question": question, "review_count": 0})
