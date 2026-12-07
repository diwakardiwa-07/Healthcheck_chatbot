"""Finds verified documents for a question."""
import json
import re

from healthbuddy.config import KNOWLEDGE_BASE_FILE

STOPWORDS = set("a an the is are am of to for at in on and or my me i what which how can do does should "
                "with your you it this that be".split())


def _words(text):
    return set(re.findall(r"[a-z0-9]+", text.lower())) - STOPWORDS


def retrieve(question, k=2):
    """✅ Return the k verified documents that share the most words with the question."""
    with open(KNOWLEDGE_BASE_FILE, encoding="utf-8") as f:
        docs = json.load(f)
    q = _words(question)
    scored = [(len(q & _words(d["text"])), d) for d in docs]
    scored = [s for s in scored if s[0] > 0]
    return [d for _, d in sorted(scored, key=lambda s: -s[0])[:k]]


def format_context(docs):
    if not docs:
        return "VERIFIED SOURCES:\n(nothing found)"
    return "VERIFIED SOURCES:\n" + "\n".join(f"[{d['source']}] {d['text']}" for d in docs)