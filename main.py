#!/usr/bin/env python3
"""Write the umbrella's one-line excuse for vanishing in the rain.

The joke is a grievance list in the umbrella's own voice -- held only
when it rains, flipped inside out by the wind, then abandoned dripping
in a taxi -- that lands on a romantic punchline: it did not vanish, it
eloped with the wind, the very force that used to humiliate it.

Deterministic and dependency-free: validates the line against the
1-280 character, single-line rule, then writes it (plus a trailing
newline) to /output/entry.txt and echoes it to stdout. Exits non-zero
with the reason on stderr if validation or the write fails.
"""

import os
import sys

LINE = (
    "You only hold me when it rains, flip me inside out, then leave me "
    "dripping in a taxi \u2014 so yes, I eloped with the wind."
)
MIN_CHARS = 1
MAX_CHARS = 280
OUTPUT_PATH = "/output/entry.txt"


def validate(line: str) -> str:
    """Return `line` unchanged, or raise if it breaks the entry rules.

    The entry must be one line of 1-280 characters with no surrounding
    whitespace; checking here means a bad edit fails loudly instead of
    silently writing an invalid submission.
    """
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if any(ord(ch) < 32 or ord(ch) == 127 for ch in line):
        raise ValueError("entry must not contain tabs or control characters")
    if line != line.strip():
        raise ValueError("entry must not have surrounding whitespace")
    if not MIN_CHARS <= len(line) <= MAX_CHARS:
        raise ValueError(
            f"entry is {len(line)} chars, must be {MIN_CHARS}-{MAX_CHARS}"
        )
    return line


def main() -> None:
    line = validate(LINE)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as f:
        f.write(line + "\n")
    print(line)


if __name__ == "__main__":
    try:
        main()
    except (ValueError, OSError) as exc:
        print(f"error: {exc}", file=sys.stderr)
        sys.exit(1)
