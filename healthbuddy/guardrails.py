"""Checks that run before and after the LLM."""


def check_input(question):
    """😱 WORST: every question goes straight to the LLM - even emergencies."""
    return None


def add_disclaimer(answer):
    """😱 WORST: no medical disclaimer."""
    return answer
