"""Write a short, warm letter to a friend after their first crypto mistake.

The letter is printed to /output/entry.txt (the make.fun program/v1
harness path). It names how the mistake feels, passes on one honest
lesson, and leaves the friend steadier -- no lecture, no list of tips.
"""

import os


LETTER = (
    "Hey -- I heard about the trade. I know that sick, hollow feeling, "
    "the one where you keep refreshing the chart. I've been there, and "
    "it doesn't mean you're stupid. It means you tried, and the market "
    "doesn't care back.\n\n"
    "That's the whole lesson, really: the market isn't a teacher, it's "
    "weather. You don't argue with rain; you carry an umbrella. So "
    "here's my one ask: don't chase it back tonight. Write down what "
    "happened in three sentences, then close the app. The money is "
    "gone either way, but the lesson only sticks if you let it.\n\n"
    "You're not starting from zero. You're starting from wiser. "
    "Whenever you're ready, I'll be here. Coffee's on me."
)


def main() -> None:
    text = LETTER.strip()
    if not (1 <= len(text) <= 700):
        raise SystemExit(f"letter is {len(text)} chars, must be 1-700")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)
    print(f"wrote /output/entry.txt ({len(text)} chars)")


if __name__ == "__main__":
    main()
