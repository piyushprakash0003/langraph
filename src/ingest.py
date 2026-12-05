"""Load .txt/.md/.pdf files from data/, chunk them, index them."""
from pathlib import Path
from .config import settings
from .vectorstore import get_store

def _read(path: Path) -> str:
    if path.suffix.lower() == ".pdf":
        try:
            from pypdf import PdfReader
            return "\n".join(p.extract_text() or "" for p in PdfReader(str(path)).pages)
        except Exception:
            return ""
    return path.read_text(encoding="utf-8", errors="ignore")

def chunk_text(text: str, size: int = 800, overlap: int = 120) -> list[str]:
    try:
        from langchain_text_splitters import RecursiveCharacterTextSplitter
        return RecursiveCharacterTextSplitter(
            chunk_size=size, chunk_overlap=overlap).split_text(text)
    except Exception:
        return [text[i:i+size] for i in range(0, len(text), size-overlap or size)]

def ingest(data_dir: Path | None = None) -> int:
    data_dir = data_dir or settings.data_dir
    chunks = []
    for path in sorted(data_dir.rglob("*")):
        if path.suffix.lower() in {".txt", ".md", ".pdf"}:
            for piece in chunk_text(_read(path)):
                if piece.strip():
                    chunks.append({"text": piece, "source": path.name})
    get_store().add(chunks)
    print(f"Indexed {len(chunks)} chunks from {data_dir}")
    return len(chunks)

if __name__ == "__main__":
    ingest()
