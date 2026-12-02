#!/usr/bin/env python3
"""The Houseplant's Complaint, One Line — make.fun bounty entry.

Writes one text message (102 characters, 19 words) to
$MAKEFUN_OUTPUT_DIR/entry.txt: a thirsty houseplant's deadpan complaint
to its owner after a week without water.

Standard library only; no network access; writes only to
MAKEFUN_OUTPUT_DIR. Deterministic: the text is a constant, so two runs
write byte-identical files.
"""

import os
import sys

ENTRY = "Seven days dry. Leaves crisp, soil dust, and I've started chewing the curtains. Bring a jug, or a will."


def validate_entry(text: str) -> None:
    """Fail loudly if the line breaks the bounty gate (one line, 1-140
    characters, at most 20 words, no newline) instead of submitting a
    bad entry."""
    if not 1 <= len(text) <= 140:
        raise ValueError(f"entry is {len(text)} characters, must be 1-140")
    if "\n" in text:
        raise ValueError("entry must be a single line")
    words = text.split()
    if len(words) > 20:
        raise ValueError(f"entry is {len(words)} words, must be at most 20")
    if text != text.strip():
        raise ValueError("entry must not start or end with whitespace")


def main() -> int:
    validate_entry(ENTRY)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if not out_dir:
        print("MAKEFUN_OUTPUT_DIR is not set", file=sys.stderr)
        return 1
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
