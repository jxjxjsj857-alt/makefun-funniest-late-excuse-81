#!/usr/bin/env python3
"""The Funniest One-Line Excuse for Being Late.

Writes exactly one original excuse (1-120 characters, one line)
to /output/entry.txt. The joke is deliberately specific rather
than a generic traffic excuse: a tiny, visual scene with the
punchline saved for the final word.
"""

import os

# Specific beats generic: "dad", "toddler" and "parallel-park"
# build the picture, then "Twice." lands the delay as a verdict.
EXCUSE = (
    "Sorry I'm late — I got stuck behind a dad teaching his "
    "toddler to parallel-park a shopping cart. Twice."
)


def main() -> None:
    if not 1 <= len(EXCUSE) <= 120:
        raise ValueError(f"excuse must be 1-120 characters, got {len(EXCUSE)}")
    if "\n" in EXCUSE or not EXCUSE.strip():
        raise ValueError("excuse must be one non-empty line")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(EXCUSE)
    os.chmod("/output/entry.txt", 0o644)


if __name__ == "__main__":
    main()
