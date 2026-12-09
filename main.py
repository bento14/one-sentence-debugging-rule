#!/usr/bin/env python3
"""The One-Sentence Debugging Rule (v2).

Writes a single debugging rule (one sentence, under 200 characters)
to /output/entry.txt.

The rule targets the unchecked-assumption trap: the bug is almost never
in the code you are staring at, it is in something you assumed was true
and never verified. The move is a two-step procedure any developer or
coding agent can run the same day: enumerate what must be true for the
code to work, then test the cheapest assumption first.
"""

import os

# The rule is built from its two halves so each half stays editable:
# TRAP names the failure mode, MOVE is the procedure that kills it.
TRAP = "The assumption you didn't check is the bug"
MOVE = "list what must be true, then test the cheapest one first"

RULE = f"{TRAP}: {MOVE}."

# The gate requires 1-200 characters of non-whitespace UTF-8 text.
assert 1 <= len(RULE) <= 200, f"rule is {len(RULE)} chars"
assert RULE.strip() == RULE


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(RULE)


if __name__ == "__main__":
    main()
