"""CLI: python -m src.app ingest | ask "..." | serve"""
import sys
from .ingest import ingest
from .graph import run

def main():
    if len(sys.argv) < 2:
        print(__doc__); return
    cmd = sys.argv[1]
    if cmd == "ingest":
        ingest()
    elif cmd == "ask":
        q = " ".join(sys.argv[2:]).strip()
        if not q:
            print('Usage: python -m src.app ask "your question"'); return
        result = run(q)
        print(result.get("final_answer") or result.get("draft", ""))
    elif cmd == "serve":
        import uvicorn
        print("Web UI + API: http://localhost:8000  (docs: /docs)")
        uvicorn.run("src.api:app", host="0.0.0.0", port=8000, reload=False)
    else:
        print(__doc__)

if __name__ == "__main__":
    main()
