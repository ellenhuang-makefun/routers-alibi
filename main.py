#!/usr/bin/env python3
"""The Router's Alibi - make.fun one-line entry.

Writes a single excuse line, in the voice of a WiFi router, to entry.txt.
The line is exactly one sentence, 23 words, 123 characters.
"""

import os

# Gate: /output/entry.txt must be UTF-8, 1-140 chars, exactly one sentence.
# This line is 123 chars, 23 words, one period at the end.
ENTRY = "I dropped you right as the verdict came in, and I'm holding your signal hostage until somebody finally dusts the top of me."

# The grader runs the program with /output mounted; OUTPUT_DIR only
# exists so the entry can be tested locally without that mount.
OUTPUT_DIR = os.environ.get("OUTPUT_DIR", "/output")


def check_entry(text: str) -> None:
    """Fail fast if the line breaks the bounty gate."""
    assert 1 <= len(text) <= 140, "entry must be 1-140 characters"
    assert text.count(".") == 1 and text.endswith("."), "entry must be exactly one sentence"


def main() -> None:
    check_entry(ENTRY)
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    path = os.path.join(OUTPUT_DIR, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
