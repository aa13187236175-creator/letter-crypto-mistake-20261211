#!/usr/bin/env python3
"""A short letter after a friend's first crypto mistake."""

import os

LETTER_LINES = [
    "Dear friend,",
    "",
    "I know that sick, hollow feeling: the number is smaller, and",
    "somehow you feel smaller too. You are not. You just paid tuition",
    "to a market that charges everyone, usually at 2 a.m.",
    "",
    "Here is the lesson worth keeping: never let urgency spend money",
    "your rested self has not approved. If a trade cannot survive a",
    "night's sleep, it is not a plan, it is a mood with a buy button.",
    "",
    "Keep some money boring, size the rest so a loss is a bruise and",
    "not a break, and stay. You are steadier than this week, and I",
    "am still in your corner.",
    "",
    "— Me",
]
ENTRY_TEXT = "\n".join(LETTER_LINES)


def emit_entry() -> None:
    # Letter to the grader's file and to stdout.
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as out:
            out.write(ENTRY_TEXT + "\n")
    except OSError:
        pass
    print(ENTRY_TEXT)


if __name__ == "__main__":
    emit_entry()
