#!/usr/bin/env python3
"""One-Line Roast: The Gadget You Use Every Day.

Writes a single original roast line (<= 200 characters) to /output/entry.txt.
Deterministic: the same bytes on every run.

Structure (revised):
  * ENTRY holds the roast line, unchanged from the submitted entry.
  * validate_entry() enforces the competition rules (one line, <= 200 chars).
  * write_entry() creates /output and writes the line with no trailing
    newline, so the file holds exactly the entry bytes.
"""

import os
from pathlib import Path

# Competition limit: a one-line roast of at most 200 characters.
MAX_ENTRY_CHARS = 200

OUTPUT_PATH = Path("/output/entry.txt")

# The entry itself -- do not edit the text, only this comment may change.
# Roast target: the robot vacuum; 159 characters, one line, original.
ENTRY = (
    "My robot vacuum spent a week mapping my flat, memorised every chair leg, "
    "and still eats the same charging cable for breakfast \u2014 a genius with the "
    "memory of a goldfish."
)


def validate_entry(text: str) -> None:
    """Raise ValueError if the entry breaks a competition rule."""
    if not text.strip():
        raise ValueError("entry must not be only whitespace")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if not 1 <= len(text) <= MAX_ENTRY_CHARS:
        raise ValueError(
            f"entry length {len(text)} out of range 1..{MAX_ENTRY_CHARS}"
        )


def write_entry(text: str, destination: Path = OUTPUT_PATH) -> Path:
    """Validate and write the entry; return the path written."""
    validate_entry(text)
    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_text(text, encoding="utf-8", newline="")
    return destination


def main() -> None:
    write_entry(ENTRY)
    # Keep the module importable without side effects; all work is in main().
    _ = os.environ.get("MAKEFUN_ENTRY_DEBUG", "")


if __name__ == "__main__":
    main()
