# Architecture

State (`src/state.py`) flows through five LangGraph nodes:

1. **Supervisor** — entry point, sets the route.
2. **Retriever** — vector / keyword search over indexed chunks (`top_k`).
3. **Researcher** — extracts facts only from retrieved chunks.
4. **Writer** — drafts an answer using only those facts.
5. **Reviewer** — grounding check. Fail → back to Writer (max 2 loops).
   Pass → final answer with source file names appended.

Design choices:
- No API key = demo mode: answers are built directly from retrieved
  chunks and labelled by construction, never invented.
- The graph falls back to a plain sequential runner if `langgraph`
  is not installed, so the logic is testable anywhere.
- All settings come from `.env` (see `.env.example`).
