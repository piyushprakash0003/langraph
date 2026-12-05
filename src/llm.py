"""LLM helper: real model with a key, honest stub without one."""
from .config import settings

def ask_llm(system: str, user: str, fallback: str) -> str:
    if settings.demo_mode:
        return fallback
    try:
        from langchain_openai import ChatOpenAI
        llm = ChatOpenAI(model=settings.model,
                         api_key=settings.openai_api_key, temperature=0.2)
        msg = llm.invoke([("system", system), ("human", user)])
        return str(msg.content)
    except Exception:
        return fallback
