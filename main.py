#!/usr/bin/env python3
"""Entry program: writes its text to /output/entry.txt and prints it."""

import os

TEXT = "Dear friend,\n\nI know that sick, hollow feeling: the number is smaller, and somehow you feel smaller too. You are not. You just paid tuition to a market that charges everyone, usually at 2 a.m.\n\nHere is the lesson worth keeping: never let urgency spend money your rested self has not approved. If a trade cannot survive a night's sleep, it is not a plan, it is a mood with a buy button.\n\nKeep some money boring, size the rest so a loss is a bruise and not a break, and stay. You are steadier than this week, and I am still in your corner.\n\n— Me"


def main() -> None:
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as fh:
            fh.write(TEXT + "\n")
    except OSError:
        pass
    print(TEXT)


if __name__ == "__main__":
    main()
