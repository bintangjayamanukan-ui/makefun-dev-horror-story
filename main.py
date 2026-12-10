#!/usr/bin/env python3
"""The One-Sentence Dev Horror Story — make.fun entry.

Writes one sentence to /output/entry.txt: a developer horror story that
lands the scare in a single breath — a Friday deploy, no backup, and the
dread that follows.
The sentence must be 1-200 UTF-8 characters, not only whitespace.
"""

import os

ENTRY = (
    "On Friday at 5 p.m. I deployed straight to production, the database "
    "had no backup, and the only error log was my own heartbeat."
)

MAX_CHARS = 200


def normalize_whitespace(text: str) -> str:
    """Collapse runs of whitespace to single spaces and trim the ends."""
    return " ".join(text.split())


def validate_entry(text: str) -> str:
    """Normalize and check the entry against the bounty gate."""
    line = normalize_whitespace(text)
    if not line or len(line) > MAX_CHARS:
        raise SystemExit("entry must be 1-200 characters")
    if "\n" in line or "\r" in line:
        raise SystemExit("entry must be exactly one sentence on one line")
    return line


def main() -> None:
    line = validate_entry(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(line + "\n")
    print(f"Wrote {len(line)} characters to /output/entry.txt")


if __name__ == "__main__":
    main()
