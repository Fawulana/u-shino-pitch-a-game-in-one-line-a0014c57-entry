#!/usr/bin/env python3
"""TIDECALL — one-line game pitch entry.

Writes a single 140-character-max pitch line to /output/entry.txt.
Deterministic, offline, stdlib only: the same bytes on every run.
"""

import os

# The pitch: a named game, a vivid hook, and a concrete moment of play.
PITCH = (
    "In TIDECALL, you are the last lighthouse keeper: your beam rewinds "
    "time for the ships you save, but each rescue erases one of your memories."
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    # The gate counts characters (1-140) and requires one line of text,
    # so the file holds exactly the pitch: no trailing newline, no extra
    # whitespace.
    assert 1 <= len(PITCH) <= 140, f"pitch is {len(PITCH)} chars"
    assert "\n" not in PITCH, "pitch must be a single line"
    assert PITCH.strip() == PITCH, "pitch must not be only whitespace"

    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(PITCH)


if __name__ == "__main__":
    main()
