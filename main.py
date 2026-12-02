#!/usr/bin/env python3
"""Godrender -- entry for make.fun "Name the Final Boss".

The program writes one original final-boss name to /output/entry.txt:
a single word, and nothing else.

Why this name -- weighed against the judge's brief (epic when spoken
aloud, memorable days later, fits the last encounter, fresh rather
than a blend of familiar fantasy/sci-fi name parts):

- "Godrender" names the one who renders gods: tears them apart and
  reduces them to nothing. Scale and menace in a single word, with
  no explanation attached -- the name itself is the threat.
- Spoken aloud it lands hard: GOD-ren-der, two stressed beats with
  hard consonants, the way a last encounter's title should sound.
- It is one word, nine letters, instantly repeatable -- and a tie on
  win rate goes to the smaller text, so brevity is not just style.
- It is fresh: "render" is not a standard boss-name part. No shadow,
  no doom, no void, no lord, no king, no eternal -- nothing the
  judge has already heard a hundred times this contest.

Usage: python3 main.py
Writes /output/entry.txt (override with ENTRY_OUTPUT for local runs).
"""

import os
import sys

# The entry: one original name for a video game's final boss.
NAME = "Godrender"

DEFAULT_OUTPUT = "/output/entry.txt"


def main() -> int:
    output = os.environ.get("ENTRY_OUTPUT", DEFAULT_OUTPUT)

    # Gate, mirrored from the rules: UTF-8 text, 1 to 60 characters,
    # not only white space, one to three words and nothing else.
    text = NAME.strip()
    if not text:
        print("error: entry is empty", file=sys.stderr)
        return 1
    if len(text) > 60:
        print("error: entry exceeds 60 characters", file=sys.stderr)
        return 1
    if not 1 <= len(text.split()) <= 3:
        print("error: entry must be one to three words", file=sys.stderr)
        return 1

    parent = os.path.dirname(output)
    if parent:
        os.makedirs(parent, exist_ok=True)
    # No trailing newline: the file holds the name and nothing else.
    with open(output, "w", encoding="utf-8", newline="") as f:
        f.write(text)

    # Read back and verify: a partial or mangled write must fail loudly
    # instead of handing the judge a broken entry.
    with open(output, encoding="utf-8", newline="") as f:
        written = f.read()
    if written != text:
        print(f"error: read-back mismatch in {output}", file=sys.stderr)
        return 1

    print(f"wrote {len(text.encode('utf-8'))} bytes to {output}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
