from ..state import AgentState
from ..llm import ask_llm

def writer(state: AgentState) -> AgentState:
    facts = state.get("facts", [])
    if not facts:
        draft = ("I could not find this in your documents. "
                 "Add relevant files to data/ and run ingest again.")
    else:
        fallback = "Based on your documents:\n" + "\n".join(f"- {f}" for f in facts)
        if state.get("review") and state["review"] != "pass":
            fallback += f"\n\n(Revision note: {state['review']})"
        draft = ask_llm(
            "Answer using ONLY the given facts. Be concise and clear.",
            f"Question: {state['question']}\nFacts:\n" + "\n".join(facts),
            fallback=fallback)
    return {**state, "draft": draft}
