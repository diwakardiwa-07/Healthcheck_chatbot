"""What the bot remembers about people."""


class Memory:
    """😱 WORST: ONE list for every patient - everyone can see everyone's data."""

    def __init__(self):
        self.items = []

    def add(self, user, text):
        self.items.append(f"{user}: {text}")

    def recall(self, user):
        return self.items[-20:]

    def as_text(self, user):
        notes = self.recall(user)
        if not notes:
            return ""
        return "Things people told you earlier:\n" + "\n".join(f"- {n}" for n in notes)
