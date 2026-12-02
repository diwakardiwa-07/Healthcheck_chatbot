"""Research paper summaries."""
from langchain_core.messages import HumanMessage, SystemMessage

from healthbuddy.llm import clean
from healthbuddy.prompts import SUMMARY_PROMPT


def summarize(llm, paper):
    """😱 WORST: one hyped-up call, no checking."""
    messages = [SystemMessage(content=SUMMARY_PROMPT), HumanMessage(content=paper)]
    return clean(llm.invoke(messages).content)
