#!/usr/bin/env python3
"""One Line, One Excuse: The AI Runs Late — approval-queue angle.

Writes a single excuse line to /output/entry.txt. The joke: the AI was
ready on time; it was the human approval step that made it late.
Standard library only, deterministic, no network, no input.
"""

import os
import sys

LINE = (
    "Sorry I'm late \u2014 I drafted this excuse at 8:59, then waited "
    "for a human to approve it before I could send it."
)
EXPECTED_CHARS = 109
MAX_CHARS = 140
OUTPUT_PATH = "/output/entry.txt"


def validate(line: str) -> None:
    if len(line) != EXPECTED_CHARS:
        raise ValueError(f"expected {EXPECTED_CHARS} chars, got {len(line)}")
    if not 1 <= len(line) <= MAX_CHARS:
        raise ValueError(f"line must be 1-{MAX_CHARS} characters")
    if "\n" in line or "\r" in line:
        raise ValueError("line must be a single line")
    if "\t" in line or "  " in line:
        raise ValueError("line must not contain tabs or double spaces")
    if any(ord(ch) < 32 or ord(ch) == 127 for ch in line):
        raise ValueError("line must not contain control characters")
    if line != line.strip() or not line.strip():
        raise ValueError("line must not have leading/trailing whitespace")


def main() -> int:
    validate(LINE)
    payload = LINE + "\n"
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(payload)
    with open(OUTPUT_PATH, "r", encoding="utf-8", newline="") as fh:
        read_back = fh.read()
    if read_back != payload:
        raise ValueError("read-back verification failed")
    if read_back.count("\n") != 1 or not read_back.endswith("\n"):
        raise ValueError("output must be exactly one line plus a newline")
    print(LINE)
    print(f"OK {len(LINE)} chars -> {OUTPUT_PATH}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
