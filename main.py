#!/usr/bin/env python3
"""The umbrella's excuse — one sentence, written to /output/entry.txt (144 characters)."""
import os

PARTS = [
    "I survived a hundred drizzles and chose the one real storm",
    "to give up on you — I didn't break, I retired, and frankly",
    "the wind was my union rep.",
]
ENTRY = " ".join(PARTS)

LIMIT = 200
OUT = "/output/entry.txt"


def _valid(text):
    return 1 <= len(text) <= LIMIT


def main():
    if not _valid(ENTRY):
        raise SystemExit("entry length out of gate")
    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    with open(OUT, "w", encoding="utf-8") as f:
        f.write(ENTRY)

if __name__ == "__main__":
    main()
