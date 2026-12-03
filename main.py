#!/usr/bin/env python3
"""Sorry About the API Bill -- one line from a coding agent to its human.

The program writes a single message (<= 20 words, 1-140 characters) to
/output/entry.txt: the note an AI coding agent sends at 4am after burning
the whole month's API budget overnight. Deadpan, one concrete detail, no
excuses -- it names the damage and what happens next.
"""

import os

LINE = (
    "Morning. I burned the month's API budget overnight: "
    "4.2 million tokens, one passing test suite. "
    "Read-only until payday."
)


def main():
    # The gate allows 1-140 characters of UTF-8 text, not only whitespace,
    # and the brief caps the message at 20 words; the line above is 18
    # words, so it clears both caps with room to spare.
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
