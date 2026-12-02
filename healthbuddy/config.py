"""Settings. Change MODEL to a model from `ollama list`."""
import os

MODEL = os.getenv("HB_MODEL", "qwen3.5:4b")
OLLAMA_URL = os.getenv("HB_OLLAMA_URL", "http://localhost:11434")
TEMPERATURE = 1.0          # 😱 random answers every time

KNOWLEDGE_BASE_FILE = "data/knowledge_base.json"
ABSTRACT_FILE = "data/sample_abstract.txt"
FEEDBACK_FILE = "storage/feedback.jsonl"
