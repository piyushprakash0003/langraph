# LangGraph RAG Multi-Agent System

A standalone, modern multi-agent system built with **LangGraph** and
**Retrieval-Augmented Generation (RAG)**. Ask a question, and a team of
agents works together to answer it from *your own documents* — with sources.

> This is a separate, independent project. It has no connection to any
> other project.

## How it works

```
Question
   |
Supervisor Agent  -- decides what to do next
   |
Retriever Agent   -- searches your documents (vector store)
   |
Research Agent    -- reads the chunks, extracts key facts
   |
Writer Agent      -- drafts an answer grounded in those facts
   |
Reviewer Agent    -- checks grounding; if weak, sends it back (max 2 loops)
   |
Final answer + sources
```

## Features

- LangGraph `StateGraph` with conditional routing and a review loop
- RAG over `.txt`, `.md` and `.pdf` files in `data/`
- Chroma vector store when available, with a no-key offline fallback
- Works in **demo mode without any API key** (stub answers from retrieved text)
- Works with OpenAI when `OPENAI_API_KEY` is set
- CLI + optional FastAPI endpoint
- Clean, GitHub-ready structure

## Quick start

```bash
python -m venv .venv
# Windows: .venv\Scripts\activate
# macOS/Linux:
source .venv/bin/activate

pip install -r requirements.txt
cp .env.example .env        # optional: add your OPENAI_API_KEY

# 1) Add documents to data/  (sample docs are already there)
# 2) Ingest them
python -m src.app ingest

# 3) Ask a question
python -m src.app ask "What is retrieval-augmented generation?"
```

No API key? It still runs — demo mode answers only from the retrieved
chunks and clearly labels itself as demo mode.

## Run on your laptop — Web UI + API

```bash
python -m src.app serve
# OR: uvicorn src.api:app --host 0.0.0.0 --port 8000
```

- **Web UI:** http://localhost:8000 — browser mein sawal pucho
- **API:** `POST http://localhost:8000/ask`  `{"question": "What is LangGraph?"}`
- **API docs:** http://localhost:8000/docs
- **Re-index documents:** `POST http://localhost:8000/ingest`

## Access it from anywhere (remote access)

Full guide: **docs/REMOTE_ACCESS.md** — short version:

1. **Same Wi-Fi:** server chalao, phone par `http://<laptop-ip>:8000` kholo.
2. **Kahin se bhi, private (recommended):** laptop + phone par Tailscale
   lagao, same account se login karo, phir phone par
   `http://<laptop-ka-tailscale-ip>:8000` kholo. Public nahi hota.
3. **Public demo link:** server chalate hue `cloudflared tunnel --url http://localhost:8000`
   ya `ngrok http 8000` — jo https link mile woh kahin se bhi khulega.
   Ye link public hai, demo ke baad band kar do.
4. **24x7 online:** saath wale `Dockerfile` se Render / Railway / Fly.io /
   Hugging Face Spaces par deploy karo; start command
   `uvicorn src.api:app --host 0.0.0.0 --port 8000` hai.

Note: laptop band = local system band. Isiliye roz ke remote use ke
liye Tailscale, aur hamesha-online ke liye deploy — dono steps guide mein hain.

## Project structure

```
src/
  app.py          CLI (ingest / ask)
  api.py          Optional FastAPI app
  config.py       Settings from .env
  state.py        Shared graph state
  graph.py        LangGraph StateGraph wiring
  vectorstore.py  Chroma + offline fallback store
  ingest.py       Load & chunk documents
  agents/
    supervisor.py  Routing
    retriever.py   Document search
    researcher.py  Fact extraction
    writer.py      Draft answer
    reviewer.py    Grounding check / loop control
data/sample_docs/  Starter documents to try instantly
tests/             Smoke test (runs without an API key)
docs/              Architecture + GitHub upload guide
```

## Tech stack

Python 3.11+, LangGraph, LangChain, ChromaDB, OpenAI (optional),
FastAPI (optional), python-dotenv.

## License

MIT — use it for learning, portfolio and interviews.
