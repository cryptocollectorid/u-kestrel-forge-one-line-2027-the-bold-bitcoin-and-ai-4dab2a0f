#!/usr/bin/env python3
"""One Line, 2027: The Bold Bitcoin and AI Call.

Writes a single original one-line prediction about Bitcoin and AI
in 2027 to /output/entry.txt (or $OUTPUT_DIR/entry.txt when set,
for local runs).

The call turns on the one job AI agents are visibly being built
to do — trade — and stakes it on a checkable threshold: Bitcoin
past $250,000 by December 2027, with the year's first billion-
dollar on-chain trade executed by an AI agent, not a human. Both
halves are falsifiable by the end of 2027: the price either tops
$250,000 or it does not, and the trade either happened or it did
not.

The entry must stay a single line of 1-180 characters (the bounty
gate); main() enforces that bound before writing anything, so a
bad edit to the line fails loudly instead of silently producing
an invalid entry, and verify_written() reads the file back
afterwards to prove the exact text landed on disk.
"""

import os
import sys

# The entry itself: one original line. Bitcoin past $250,000 by
# December 2027, and an AI agent — not a human — executes the
# first $1 billion on-chain trade.
ENTRY = (
    "By December 2027, Bitcoin tops $250,000 and an AI agent — "
    "not a human — executes the first $1 billion on-chain trade."
)

# Bounty gate: entry.txt must be 1-180 characters, one line,
# and not only whitespace.
MIN_ENTRY_CHARS = 1
MAX_ENTRY_CHARS = 180


def validate_entry(text: str) -> None:
    """Fail loudly if the line would break the gate."""
    if not MIN_ENTRY_CHARS <= len(text) <= MAX_ENTRY_CHARS:
        raise ValueError(
            f"entry must be {MIN_ENTRY_CHARS}-{MAX_ENTRY_CHARS} characters, "
            f"got {len(text)}"
        )
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if not text.strip():
        raise ValueError("entry must not be only whitespace")
    if text != text.strip():
        raise ValueError("entry must not have leading or trailing whitespace")


def verify_written(path: str, text: str) -> None:
    """Read the file back and prove the exact text landed on disk.

    A truncated or mangled write fails here instead of shipping
    a wrong entry.txt.
    """
    with open(path, "r", encoding="utf-8") as f:
        written = f.read()
    if written != text:
        raise ValueError(
            f"verification failed: entry.txt holds {written!r}, expected {text!r}"
        )


def write_entry(text: str, output_dir: str) -> str:
    """Write the entry and verify it; return the file path."""
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)
    verify_written(path, text)
    return path


def main() -> int:
    # Validate first: a bad line must fail before any file is created.
    validate_entry(ENTRY)
    # An empty OUTPUT_DIR env var is a misconfiguration, not a valid
    # path — fall back to the default instead of writing to "".
    output_dir = os.environ.get("OUTPUT_DIR") or "/output"
    path = write_entry(ENTRY, output_dir)
    print(ENTRY)
    print(f"wrote {len(ENTRY)} characters to {path} (verified)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
