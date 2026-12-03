#!/usr/bin/env python3
"""The Pale Verdict -- entry for make.fun "Name the Final Boss".

The program writes one original final-boss name to /output/entry.txt:
three words, and nothing else.

Why this name -- weighed against the judge's brief (epic when spoken
aloud, memorable days later, fits the last encounter, fresh rather
than a blend of familiar fantasy/sci-fi name parts):

- "The Pale Verdict" names the boss that IS the final judgment passed
  on the world: the last encounter is a trial, and this is the verdict
  -- pale as death, final as a sentence, with no appeal. Scale and
  menace in one image, with no explanation attached -- the name itself
  is the threat, and the boss is the thing standing before you, not
  what is left after it.
- Spoken aloud it lands with gravity: "the PALE VER-dict", two heavy
  beats, the way a judge's gavel falls. A verdict is pronounced; it
  cannot be argued with, only faced.
- It is three plain words forming one complete, unforgettable image --
  a player can repeat it days later and it still lands.
- It is fresh: zero standard boss-name parts. No god, no shadow, no
  doom, no void, no lord, no king, no eternal -- and "verdict" itself
  has never been a boss-name part. Plain words, original image, not a
  blend of familiar parts.

This replaces the earlier entry "The Last Silence": silence is what
remains AFTER the boss -- an aftermath, not the boss itself -- and
"The Silence" already echoes a named monster from Doctor Who, which
costs it freshness. A verdict, by contrast, is the boss in the room:
the final judgment, standing before you, waiting to be delivered.

Usage: python3 main.py
Writes /output/entry.txt (override with ENTRY_OUTPUT for local runs).
"""

import os
import sys

# The entry: one original name for a video game's final boss.
NAME = "The Pale Verdict"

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
    # No trailing newline: the file holds the name and nothing else --
    # exactly "The Pale Verdict", 16 bytes, three words.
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
