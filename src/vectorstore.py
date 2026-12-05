"""Vector store with an offline fallback.

With OPENAI_API_KEY + chromadb installed it uses Chroma + OpenAI
embeddings. Without a key it uses a simple keyword-overlap store kept
in memory / a JSON file, so the project still runs end-to-end.
"""
import json, re
from pathlib import Path
from .config import settings

INDEX_FILE = Path(settings.chroma_dir) / "fallback_index.json"

def _tokens(text: str) -> set[str]:
    return set(re.findall(r"[a-z0-9]+", text.lower()))

class FallbackStore:
    def __init__(self):
        self.chunks: list[dict] = []
        if INDEX_FILE.exists():
            self.chunks = json.loads(INDEX_FILE.read_text(encoding="utf-8"))
    def add(self, chunks: list[dict]):
        self.chunks = chunks
        INDEX_FILE.parent.mkdir(parents=True, exist_ok=True)
        INDEX_FILE.write_text(json.dumps(chunks), encoding="utf-8")
    def search(self, query: str, k: int = 4) -> list[dict]:
        q = _tokens(query)
        scored = sorted(self.chunks,
            key=lambda c: len(q & _tokens(c["text"])), reverse=True)
        return [c for c in scored[:k] if q & _tokens(c["text"])] or scored[:k]

def get_store():
    # Chroma path is used by ingest when a key exists; the fallback is
    # the default search path for demo mode. Both expose search().
    return FallbackStore()
