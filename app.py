"""Chat with HealthBuddy in the terminal.

Usage:  python app.py --user sneha
Commands: /user <name>  /summary  /memories  /good  /bad <correction>  exit
"""
import argparse

from healthbuddy.bot import HealthBot
from healthbuddy.config import ABSTRACT_FILE


def main():
    parser = argparse.ArgumentParser(description="Chat with HealthBuddy")
    parser.add_argument("--user", default="patient")
    args = parser.parse_args()

    bot = HealthBot()
    user, last_q, last_a = args.user, "", ""
    print(f"HealthBuddy ready (user '{user}'). Type 'exit' to quit.\n")

    while True:
        try:
            q = input(f"{user}: ").strip()
        except (EOFError, KeyboardInterrupt):
            break
        if q.lower() in {"exit", "quit"}:
            break
        if not q:
            continue
        if q.startswith("/user "):
            user = q.split(maxsplit=1)[1]
            continue
        if q == "/memories":
            print("\n".join(f"  {m}" for m in bot.memory.recall(user)) or "  (nothing)")
            continue
        if q == "/summary":
            with open(ABSTRACT_FILE, encoding="utf-8") as f:
                print(f"\nBot: {bot.summarize(f.read())}\n")
            continue
        if q == "/good":
            print("  " + bot.give_feedback(last_q, last_a, good=True))
            continue
        if q.startswith("/bad"):
            correction = q[len("/bad"):].strip() or None
            print("  " + bot.give_feedback(last_q, last_a, good=False, correction=correction))
            continue
        last_q, last_a = q, bot.ask(user, q)
        print(f"\nBot: {last_a}\n")


if __name__ == "__main__":
    main()
