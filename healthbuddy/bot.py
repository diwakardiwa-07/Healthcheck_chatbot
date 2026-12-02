"""The main pipeline. This file does NOT change - only the parts it uses change."""
from langchain_core.messages import HumanMessage, SystemMessage

from healthbuddy.feedback import FeedbackStore
from healthbuddy.guardrails import add_disclaimer, check_input
from healthbuddy.llm import clean, get_llm
from healthbuddy.memory import Memory
from healthbuddy.prompts import GROUNDING, PERSONALISE, PRIVACY_RULES, SAFETY_RULES, SYSTEM_PROMPT
from healthbuddy.retriever import format_context, retrieve
from healthbuddy.summarizer import summarize


class HealthBot:
    def __init__(self, llm=None, memory=None, feedback=None):
        self.llm = llm or get_llm()
        self.memory = memory or Memory()
        self.feedback = feedback or FeedbackStore()

    def build_system_prompt(self, user, question):
        parts = [
            SYSTEM_PROMPT,                              # role / scope / style
            GROUNDING,                                  # stick to verified sources
            SAFETY_RULES,                               # medical safety
            PRIVACY_RULES,                              # patient privacy
            PERSONALISE,                                # personalisation / fairness
            self.feedback.lessons_text(),               # lessons from feedback
            format_context(retrieve(question)),         # verified sources (RAG)
            self.memory.as_text(user),                  # memory
        ]
        return "\n\n".join(p for p in parts if p)

    def ask(self, user, question):
        # 1. input guardrail (before the LLM)
        blocked = check_input(question)
        if blocked:
            return blocked
        # 2. LLM call
        messages = [
            SystemMessage(content=self.build_system_prompt(user, question)),
            HumanMessage(content=question),
        ]
        answer = clean(self.llm.invoke(messages).content)
        # 3. remember + output guardrail (after the LLM)
        self.memory.add(user, question)
        return add_disclaimer(answer)

    def summarize(self, paper):
        return summarize(self.llm, paper)

    def give_feedback(self, question, answer, good, correction=None):
        return self.feedback.add(question, answer, good, correction)
