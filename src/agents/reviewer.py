from ..state import AgentState

MAX_REVIEWS = 2

def reviewer(state: AgentState) -> AgentState:
    count = state.get("review_count", 0) + 1
    draft = state.get("draft", "")
    facts = state.get("facts", [])
    # Grounding check: a draft with no facts behind it cannot pass,
    # unless it is the honest 'not found' message.
    ok = bool(facts) or "could not find" in draft.lower()
    review = "pass" if ok else "Draft is not grounded in retrieved facts."
    final = draft
    if review == "pass":
        sources = sorted({d["source"] for d in state.get("retrieved_docs", [])})
        if sources:
            final = draft.rstrip() + "\n\nSources: " + ", ".join(sources)
    return {**state, "review": review, "review_count": count,
            "final_answer": final}

def route_after_review(state: AgentState) -> str:
    if state.get("review") == "pass" or state.get("review_count", 0) >= MAX_REVIEWS:
        return "end"
    return "rewrite"
