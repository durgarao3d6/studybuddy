"""Create a client only when requested. Never switch providers on failure."""
import os
from pathlib import Path

from dotenv import load_dotenv


def get_llm(temperature: float = 0.0):
    load_dotenv(Path(__file__).resolve().parents[1] / ".env")
    provider = os.getenv("LLM_PROVIDER", "groq").strip().lower()
    if provider == "groq":
        if not os.getenv("GROQ_API_KEY", "").strip():
            raise ValueError("Set GROQ_API_KEY in your local .env file.")
        from langchain_groq import ChatGroq

        return ChatGroq(model=os.getenv("GROQ_MODEL") or "openai/gpt-oss-20b",
                        temperature=temperature)
    if provider == "ollama":
        from langchain_ollama import ChatOllama

        return ChatOllama(model=os.getenv("OLLAMA_MODEL") or "llama3.2:3b",
                          base_url="http://localhost:11434", temperature=temperature)
    raise ValueError("LLM_PROVIDER must be groq or ollama")
