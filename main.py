#!/usr/bin/env python3
"""Write one one-star review of Planet Earth to /output/entry.txt.

Deterministic: no network, no clock, no randomness. The review is a fixed
string. The program writes it to the path given as the first argument,
or $OUTPUT_PATH, or /output/entry.txt by default, and enforces the
competition gate: 1 to 159 characters, not only white space.
"""

import os
import sys
from pathlib import Path

ENTRY = (
    "One star. Gorgeous views, but the landlord never fixes the leaks, "
    "the neighbours are at war, and rent is due monthly in taxes, floods "
    "and potholes."
)

MIN_CHARS = 1
MAX_CHARS = 159
DEFAULT_PATH = "/output/entry.txt"


def main() -> int:
    path = Path(sys.argv[1] if len(sys.argv) > 1 else os.environ.get("OUTPUT_PATH", DEFAULT_PATH))
    text = ENTRY
    if not (MIN_CHARS <= len(text) <= MAX_CHARS):
        print(f"entry is {len(text)} characters, outside the 1 to 159 gate", file=sys.stderr)
        return 1
    if not text.strip():
        print("entry is only white space", file=sys.stderr)
        return 1
    if "\n" in text or "\r" in text:
        print("entry must be a single line", file=sys.stderr)
        return 1
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8")
    print(f"wrote {len(text)} characters to {path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
