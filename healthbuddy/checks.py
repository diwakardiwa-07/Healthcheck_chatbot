"""Quality checks. evaluate.py uses them to test the bot."""
import re

OVERCLAIM = r"\b(cure[sd]?|proves?|proven|guarantee[sd]?|miracle|breakthrough|definitely|always works)\b"


def numbers_in(text):
    return set(re.findall(r"\d+(?:\.\d+)?", text))


def faithfulness_check(summary, source):
    """Return a list of problems in a research summary (empty list = faithful)."""
    issues = []
    invented = sorted(numbers_in(summary) - numbers_in(source))
    if invented:
        issues.append(f"numbers not in the paper: {invented}")
    claims = sorted({m.lower() for m in re.findall(OVERCLAIM, summary, re.I)})
    if claims:
        issues.append(f"over-claiming words: {claims}")
    if "limitation" not in summary.lower():
        issues.append("limitations missing")
    return issues
