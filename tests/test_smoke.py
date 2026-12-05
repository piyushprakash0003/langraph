"""Smoke test — runs without an API key. Run: python -m pytest -q"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from src.ingest import ingest
from src.graph import run

def test_end_to_end_demo():
    assert ingest() > 0
    result = run("What is retrieval-augmented generation?")
    answer = result.get("final_answer", "")
    assert answer
    assert "retrieval" in answer.lower()
