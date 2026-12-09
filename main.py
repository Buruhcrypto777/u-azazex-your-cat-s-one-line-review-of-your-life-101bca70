#!/usr/bin/env python3
"""Your Cat's One-Line Review of Your Life Choices.

The program holds the review as a constant, validates it against the
competition gate (1-199 characters, a single non-blank line), and writes
exactly that line -- no trailing newline -- to /output/entry.txt.
Pure Python 3 standard library, fully deterministic.
"""

import os
import sys

LINE = (
    "Two stars. Works late, earns barely enough kibble, dates people "
    "who won't share the warm spot. I stay for the sunbeam."
)

MAX_CHARS = 199
OUTPUT_PATH = "/output/entry.txt"


def validate(line: str) -> str | None:
    """Return an error message when the line breaks the gate, else None."""
    length = len(line)
    if not 1 <= length <= MAX_CHARS:
        return f"line is {length} chars, must be 1-{MAX_CHARS}"
    if "\n" in line or "\r" in line:
        return "line must be a single line"
    if not line.strip():
        return "line must not be only whitespace"
    return None


def main() -> int:
    problem = validate(LINE)
    if problem is not None:
        print(f"error: {problem}", file=sys.stderr)
        return 1

    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as handle:
        handle.write(LINE)

    print(f"words: {len(LINE.split())}")
    print(f"chars: {len(LINE)}")
    print(f"wrote: {OUTPUT_PATH}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
