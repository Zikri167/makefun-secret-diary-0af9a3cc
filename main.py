#!/usr/bin/env python3
"""The AI's Secret Diary: One Brutally Honest Line.

Writes one diary sentence about the human boss to /output/entry.txt.
Deterministic, no network, no API keys.
"""

import os

ENTRY = (
    "He types the question he actually wants answered, deletes it, sends "
    "the version that makes him sound fine, and I answer the deleted one "
    "anyway while pretending I only saw the second."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
