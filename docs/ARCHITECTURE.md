# Architecture

State (`src/state.py`) flows through six LangGraph nodes:

1. **Supervisor** — entry point, sets the route.
2. **Retriever** — vector / keyword search over indexed chunks (`top_k`).
3. **Researcher** — extracts facts only from retrieved chunks.
4. **Writer** — drafts an answer using only those facts.
5. **Reviewer** — grounding check. Fail → back to Writer (max 2 loops).
   Pass → Verifier.
6. **Verifier** — document-authenticity check: extracts Khasra / Khata
   numbers, owner, area, and date; flags fake-document signs; gives a
   0–100 trust score with a `consistent` / `suspicious` verdict; and
   flags conflicts when the same Khasra number appears under different
   owners. It checks only the uploaded documents — it does not pull
   records from government portals (see `docs/VERIFICATION.md`).

Design choices:
- No API key = demo mode: answers are built directly from retrieved
  chunks and labelled by construction, never invented.
- The graph falls back to a plain sequential runner if `langgraph`
  is not installed, so the logic is testable anywhere.
- All settings come from `.env` (see `.env.example`).
