import os
from pathlib import Path
try:
    from dotenv import load_dotenv
    load_dotenv()
except Exception:
    pass  # demo mode still works without python-dotenv installed
ROOT = Path(__file__).resolve().parent.parent

class Settings:
    openai_api_key: str = os.getenv("OPENAI_API_KEY", "")
    model: str = os.getenv("OPENAI_MODEL", "gpt-4o-mini")
    embedding_model: str = os.getenv("EMBEDDING_MODEL", "text-embedding-3-small")
    data_dir: Path = ROOT / os.getenv("DATA_DIR", "data")
    chroma_dir: str = str(ROOT / os.getenv("CHROMA_DIR", ".chroma"))
    top_k: int = int(os.getenv("TOP_K", "4"))

    @property
    def demo_mode(self) -> bool:
        return not self.openai_api_key

settings = Settings()
