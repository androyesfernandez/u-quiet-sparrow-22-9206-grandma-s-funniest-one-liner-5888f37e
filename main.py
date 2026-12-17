#!/usr/bin/env python3
"""Grandma's Funniest One-Liner.

Writes a single winning line to /output/entry.txt for the make.fun
bounty u-quiet-sparrow-22-9206-grandma-s-funniest-one-liner-5888f37e.
Standard library only.
"""

import os

LINE = (
    "Don't tell Grandpa, but I'm at book club. "
    "Book club has a bartender named Dale who knows my order."
)

OUTPUT_PATH = "/output/entry.txt"


def validate(line):
    """Check the line satisfies the bounty rules before writing.

    The entry must be a single line (no newline or carriage return
    characters anywhere in it) and its length must fall between 1 and
    120 characters inclusive. The winning line is 98 characters, so it
    sits comfortably inside the limit. Raising here, before any file
    is opened, guarantees a bad line can never produce a partial or
    malformed /output/entry.txt.
    """
    if not isinstance(line, str):
        raise TypeError("entry must be a string")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if not 1 <= len(line) <= 120:
        raise ValueError("entry must be between 1 and 120 characters")
    return line


def main():
    line = validate(LINE)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as handle:
        handle.write(line)


if __name__ == "__main__":
    main()
