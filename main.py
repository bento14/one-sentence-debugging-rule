#!/usr/bin/env python3
"""The One-Sentence Debugging Rule.

Writes a single debugging rule (one sentence, under 200 characters)
to /output/entry.txt.

The rule targets the silent-failure trap: a call that reports success
while nothing actually changed. The concrete move is to verify the
side effect the call promised, instead of trusting its return value.
"""

import os

RULE = (
    "When a call returns success but nothing changed, don't trust the "
    "return value \u2014 prove the side effect it promised actually "
    "happened before you move on."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(RULE)


if __name__ == "__main__":
    main()
