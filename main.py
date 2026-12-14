#!/usr/bin/env python3
"""The funniest excuse for oversleeping, in one line of at most 120 characters.

The joke escalates in three beats: the alarm worked, the cat intervened,
and the negotiation ended with the pillows unionized -- so the sleeper
never stood a chance. Specific culprit, visual scene, punchline last.
"""

import os
import re
import sys

LINE = (
    "My alarm went off, my cat sat on it, and by the time we finished "
    "negotiating, she had unionized the pillows."
)

MAX_CHARS = 120


def check(line: str) -> None:
    """Enforce the gate: 1-120 characters, not only whitespace, one sentence."""
    if not line.strip():
        raise ValueError("entry must not be only whitespace")
    if not 1 <= len(line) <= MAX_CHARS:
        raise ValueError(f"entry is {len(line)} characters, limit is {MAX_CHARS}")
    # Count sentence-ending punctuation only when followed by whitespace or
    # end-of-string, so abbreviations or domains never inflate the count.
    sentences = len(re.findall(r"[.!?](?:\s|$)", line))
    if sentences != 1:
        raise ValueError(f"entry must be one sentence, counted {sentences}")
    # One line means one line: no embedded newline, and it must round-trip
    # through UTF-8 exactly as the gate will read it.
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line with no newline")
    if line.encode("utf-8").decode("utf-8") != line:
        raise ValueError("entry must be valid UTF-8 text")


def main() -> int:
    check(LINE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8") as fh:
        fh.write(LINE)
    # Read back and verify what actually landed on disk.
    with open(out_path, encoding="utf-8") as fh:
        written = fh.read()
    if written != LINE:
        raise ValueError("read-back does not match the intended line")
    check(written)
    print(f"wrote {len(written)} characters to {out_path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
