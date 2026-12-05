"""FastAPI app: Web UI at /, API at /ask, auto docs at /docs.
Run:  python -m src.app serve   OR   uvicorn src.api:app --host 0.0.0.0 --port 8000
"""
from fastapi import FastAPI
from fastapi.responses import HTMLResponse
from pydantic import BaseModel
from .graph import run
from .ingest import ingest

app = FastAPI(title="LangGraph RAG Multi-Agent System")

class AskRequest(BaseModel):
    question: str

@app.get("/health")
def health():
    return {"status": "ok"}

@app.post("/ask")
def ask(req: AskRequest):
    result = run(req.question)
    return {"answer": result.get("final_answer") or result.get("draft", ""),
            "sources": sorted({d["source"] for d in result.get("retrieved_docs", [])}),
            "verification": result.get("verification", {})}

@app.post("/ingest")
def do_ingest():
    return {"indexed_chunks": ingest()}

HTML = """<!doctype html><html><head><meta charset="utf-8">
<title>RAG Multi-Agent</title><meta name="viewport" content="width=device-width,initial-scale=1">
<style>body{font-family:system-ui;max-width:720px;margin:40px auto;padding:0 16px}
textarea{width:100%;height:90px}button{padding:10px 18px;margin-top:8px}
#out{white-space:pre-wrap;background:#f6f6f6;padding:16px;border-radius:8px;margin-top:16px}</style>
</head><body><h2>LangGraph RAG Multi-Agent System</h2>
<p>Ask questions from your documents — the agents search them and answer with sources.</p>
<textarea id="q" placeholder="What is retrieval-augmented generation?"></textarea>
<button onclick="ask()">Ask</button><div id="out"></div>
<script>async function ask(){document.getElementById('out').textContent='Agents are working...';
const r=await fetch('/ask',{method:'POST',headers:{'Content-Type':'application/json'},
body:JSON.stringify({question:document.getElementById('q').value})});
const d=await r.json();document.getElementById('out').textContent=d.answer+
(d.sources&&d.sources.length?'\\n\\nSources: '+d.sources.join(', '):'');}</script>
</body></html>"""

@app.get("/", response_class=HTMLResponse)
def home():
    return HTML
