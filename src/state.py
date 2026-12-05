from typing import TypedDict

class AgentState(TypedDict, total=False):
    question: str
    retrieved_docs: list[dict]   # {"text": str, "source": str}
    facts: list[str]
    draft: str
    review: str                  # "pass" or feedback text
    review_count: int
    final_answer: str
    route: str
    # Verifier agent output: {"checked": bool, "reason": str,
    # "extracted_fields": list[dict], "trust_score": int | None,
    # "verdict": "consistent" | "suspicious" | "not_checked",
    # "fake_signs": list[str], "conflicts": list[str]}
    verification: dict
