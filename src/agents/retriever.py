from ..state import AgentState
from ..config import settings
from ..vectorstore import get_store

def retriever(state: AgentState) -> AgentState:
    docs = get_store().search(state["question"], k=settings.top_k)
    return {**state, "retrieved_docs": docs}
