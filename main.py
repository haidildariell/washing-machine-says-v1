#!/usr/bin/env python3
"""The Funniest Thing Your Washing Machine Would Say.

Writes a single first-person one-liner from the washing machine
to /output/entry.txt. No external dependencies, no file reads.
"""

import os

MAX_CHARS = 180

LINE = "I ate one sock on purpose \u2014 the other one was already plotting its escape through the lint trap."


def validate(line):
    """Gate: one line, UTF-8, 1-180 chars, not whitespace-only."""
    if not line or not line.strip():
        raise ValueError("entry must not be empty or whitespace-only")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if len(line) > MAX_CHARS:
        raise ValueError("entry exceeds %d characters" % MAX_CHARS)
    line.encode("utf-8")
    return line


def main():
    entry = validate(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(entry + "\n")


if __name__ == "__main__":
    main()
