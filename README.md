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
Verifier Agent    -- checks documents for authenticity (see below)
   |
Final answer + sources + verification report
```

## Features

- LangGraph `StateGraph` with conditional routing and a review loop
- RAG over `.txt`, `.md` and `.pdf` files in `data/`
- Chroma vector store when available, with a no-key offline fallback
- Works in **demo mode without any API key** (stub answers from retrieved text)
- Works with OpenAI when `OPENAI_API_KEY` is set
- CLI + optional FastAPI endpoint
- Clean, GitHub-ready structure

## Document verification (land records)

The sixth agent, **Verifier**, runs after the Reviewer. It extracts
Khasra / Khata numbers, owner names, area, and dates from the retrieved
documents, flags fake-document signs (missing identifiers, placeholder
text), gives a 0–100 trust score with a `consistent` / `suspicious`
verdict, and flags conflicts when the same Khasra number appears under
different owners in different documents. The report is included in the
answer and in the `verification` field of the `/ask` API response.

Honest limit: this system cannot pull records from a government portal
by itself — portals such as Bhulekh need a district selection and a
captcha. Verification here is against the uploaded documents, plus a
manual official-portal checklist (Bihar Bhumi / NGDRS / DigiLocker
steps) in `docs/VERIFICATION.md`. Only a match on the official portal
is proof that a document is genuine.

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

- **Web UI:** http://localhost:8000 — ask questions in your browser
- **API:** `POST http://localhost:8000/ask`  `{"question": "What is LangGraph?"}`
- **API docs:** http://localhost:8000/docs
- **Re-index documents:** `POST http://localhost:8000/ingest`

## Access it from anywhere (remote access)

Full guide: **docs/REMOTE_ACCESS.md** — short version:

1. **Same Wi-Fi:** start the server, then open `http://<laptop-ip>:8000` on your phone.
2. **From anywhere, private (recommended):** install Tailscale on
   your laptop and phone, log in with the same account, then open
   `http://<laptop-tailscale-ip>:8000` on your phone. It is not public.
3. **Public demo link:** while the server is running, run
   `cloudflared tunnel --url http://localhost:8000`
   or `ngrok http 8000` — the https link you get opens from anywhere.
   The link is public, so close the tunnel after the demo.
4. **Online 24x7:** deploy with the included `Dockerfile` on Render /
   Railway / Fly.io / Hugging Face Spaces; the start command is
   `uvicorn src.api:app --host 0.0.0.0 --port 8000`.

Note: if the laptop is off, the local system is off too. So use
Tailscale for daily remote use, and a deployment for always-online
use — both steps are in the guide.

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
    verifier.py    Document authenticity check (trust score, conflicts)
data/sample_docs/  Starter documents to try instantly
tests/             Smoke test (runs without an API key)
docs/              Architecture + GitHub upload guide + verification checklist
```

## Tech stack

Python 3.11+, LangGraph, LangChain, ChromaDB, OpenAI (optional),
FastAPI (optional), python-dotenv.

## License

MIT — use it for learning, portfolio and interviews.
