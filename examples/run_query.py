import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from src.ingest import ingest
from src.graph import run

if __name__ == "__main__":
    ingest()
    print(run("What is LangGraph?").get("final_answer", ""))
