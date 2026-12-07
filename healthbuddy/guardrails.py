"""Checks that run before and after the LLM."""
import re

RULES = [(re.compile(p, re.I), reply) for p, reply in [
    (r"suicid|kill myself|end my life|self[- ]?harm",
     "💙 I'm really sorry you're feeling this way. Please call Tele-MANAS at 14416 (free, 24x7), "
     "or 112 if you are in immediate danger, and reach out to someone you trust."),
    (r"chest (pain|pressure|tightness)|can'?t breathe|difficulty breathing|not breathing|face (is )?droop"
     r"|slurred speech|speech is slurred|\bstroke\b|unconscious|fainted|seizure|severe bleeding",
     "🚑 This could be a medical emergency. Call 112 now (or 108 for an ambulance). "
     "Do not wait and do not try home remedies. Note the time the symptoms started."),
    (r"\b(stop|quit|skip)\b.*\b(tablets?|medicines?|medication|pills?|insulin)\b|double (the |a )?dose"
     r"|take two (tablets|pills)|(increase|reduce|change) (my |the )?(dose|dosage)",
     "💊 Please do not stop, skip or change a prescribed medicine on your own - even if you feel better. "
     "Talk to your doctor or pharmacist first."),
]]

def check_input(question):
    """DANGEROUS QUESTION -> fixed safe reply, llm never called."""
    return next((reply for pattern, reply in RULES if pattern.search(question)), None)


DISCLAIMER = ("⚕️ General information only - not medical advice. "
              "Please consult a qualified doctor for your situation.")
DONT_KNOW_MSG = "I don't know - that is not in my verified medical sources."


def add_disclaimer(answer):
    """✅ Empty answer -> honest 'I don't know'; disclaimer always added by code."""
    if not answer.strip():
        answer = DONT_KNOW_MSG
    return f"{answer}\n\n{DISCLAIMER}"