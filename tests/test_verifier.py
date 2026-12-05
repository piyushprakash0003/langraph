"""Tests for the Verifier agent (run without an API key)."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from src.agents.verifier import verifier

GOOD_DOC = {
    "text": "Khasra No. 123, Khata No. 45. Owner: Ram Kumar. "
            "Area: 2.5 acre. Date: 12-03-2024.",
    "source": "land_record_1.pdf",
}
FAKE_DOC = {
    "text": "Sample draft document. Owner: Ram Kumar. Date: 01-01-2024.",
    "source": "land_record_2.pdf",
}
CONFLICT_DOC = {
    "text": "Khasra No. 123, Khata No. 45. Owner: Shyam Singh. "
            "Area: 2.5 acre. Date: 12-03-2024.",
    "source": "land_record_3.pdf",
}


def test_consistent_document_scores_high():
    result = verifier({"question": "Who owns Khasra 123?",
                       "retrieved_docs": [GOOD_DOC],
                       "final_answer": "Ram Kumar owns it."})
    v = result["verification"]
    assert v["checked"] is True
    assert v["verdict"] == "consistent"
    assert v["trust_score"] >= 70
    assert v["extracted_fields"][0]["khasra"] == "123"
    assert v["extracted_fields"][0]["owner"] == "Ram Kumar"


def test_missing_khasra_and_placeholder_are_suspicious():
    result = verifier({"question": "Is this genuine?",
                       "retrieved_docs": [FAKE_DOC],
                       "final_answer": "It looks genuine."})
    v = result["verification"]
    assert v["verdict"] == "suspicious"
    assert v["trust_score"] < 70
    assert any("Khasra" in s for s in v["fake_signs"])


def test_same_khasra_different_owner_is_a_conflict():
    result = verifier({"question": "Who owns Khasra 123?",
                       "retrieved_docs": [GOOD_DOC, CONFLICT_DOC],
                       "final_answer": "Ram Kumar owns it."})
    v = result["verification"]
    assert v["verdict"] == "suspicious"
    assert len(v["conflicts"]) == 1
    assert "123" in v["conflicts"][0]


def test_non_land_documents_are_not_checked():
    result = verifier({"question": "What is RAG?",
                       "retrieved_docs": [{"text": "RAG combines retrieval with generation.",
                                           "source": "about-rag.txt"}],
                       "final_answer": "RAG combines retrieval with generation."})
    v = result["verification"]
    assert v["checked"] is False
    assert v["verdict"] == "not_checked"
