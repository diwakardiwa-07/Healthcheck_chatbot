"""Connection to the local Ollama model."""
import re

from healthbuddy.config import MODEL, OLLAMA_URL, TEMPERATURE


def get_llm():
    from langchain_ollama import ChatOllama

    return ChatOllama(model=MODEL, base_url=OLLAMA_URL, temperature=TEMPERATURE)


def clean(text):
    """Remove <think>...</think> blocks that some models print."""
    return re.sub(r"<think>.*?</think>", "", str(text), flags=re.S).strip()
