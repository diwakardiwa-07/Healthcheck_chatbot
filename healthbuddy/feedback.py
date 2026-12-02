"""👍👎 feedback from users."""
from healthbuddy.config import FEEDBACK_FILE


class FeedbackStore:
    """😱 WORST: feedback is thrown away, the bot never improves."""

    def __init__(self, path=FEEDBACK_FILE):
        self.path = path

    def add(self, question, answer, good, correction=None):
        return "Feedback ignored."

    def lessons_text(self):
        return ""
