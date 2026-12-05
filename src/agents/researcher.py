from ..state import AgentState
from ..llm import ask_llm

def researcher(state: AgentState) -> AgentState:
    docs = state.get("retrieved_docs", [])
    context = "\n\n".join(d["text"] for d in docs)
    fallback = [d["text"].strip()[:300] for d in docs]
    if not docs:
        return {**state, "facts": []}
    answer = ask_llm(
        "Extract only facts stated in the context, one per line.",
        f"Question: {state['question']}\n\nContext:\n{context}",
        fallback="\n".join(fallback))
    facts = fallback if answer == "\n".join(fallback) else [
        line.strip("- ") for line in answer.splitlines() if line.strip()]
    return {**state, "facts": facts}
