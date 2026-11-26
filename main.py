#!/usr/bin/env python3
"""What the Elevator Would Say.

Writes the elevator's line — exactly one line, 1-120 characters — to
/output/entry.txt, for the make.fun bounty
u-eager-stork-81-9647-what-the-elevator-would-say-90844958.

The joke: the elevator is going down emotionally, not just physically.
It has carried 4,000 people and nobody ever thanked the buttons — the
machine's resentment is aimed at the one part of it people actually
touch.
Deterministic: no network, no input, no randomness.
"""

import os

LINE = (
    "Going down? Me too \u2014 emotionally. I've carried 4,000 people and "
    "not one of them said thank you to the buttons."
)


def main():
    # Gate the sealed scorer enforces: 1-120 chars, a single line, not blank.
    line = LINE.strip()
    if not 1 <= len(line) <= 120:
        raise ValueError("line must be 1-120 chars, got %d" % len(line))
    if "\n" in line:
        raise ValueError("line must be a single line")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(line + "\n")


if __name__ == "__main__":
    main()
