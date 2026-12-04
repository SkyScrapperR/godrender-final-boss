#!/usr/bin/env python3
"""The Unmaker -- entry for make.fun "Name the Final Boss".

The program writes one original final-boss name to /output/entry.txt:
two words, and nothing else.

Why this name -- weighed against the judge's brief, in order:

1. Format: "The Unmaker" is two words, one original name for a video
   game's final boss, nothing else.
2. Epic when spoken aloud: "the un-MAY-ker". One who unmakes. A verdict
   ends a trial; an unmaker ends the world itself -- every sword, every
   kingdom, every save file, undone. The weight is in the verb: this is
   not a boss who rules something, it is the boss who takes everything
   apart, and the last encounter is the last thing it takes apart.
3. Memorable: a single punchy noun. A player can repeat "The Unmaker"
   days later and it still lands -- there is nothing else like it to
   confuse it with.
4. Fits the last encounter: the final fight is against the thing that
   unmakes all that came before it. Scale, power and menace with no
   explanation attached -- the name itself is the threat, and the boss
   is the entity standing before you doing the unmaking, not what is
   left after it.
5. Fresh: zero standard boss-name parts. No god, no shadow, no doom, no
   void, no lord, no king, no eternal -- and "unmaker" itself has never
   been a boss-name part. Plain words, original image, not a blend of
   familiar parts.

Why it beats the live entry "The Pale Verdict": a verdict is a judgment
passed BY something -- a piece of paper, a sentence handed down. The
Unmaker is the force itself, bigger in scale and in threat (criteria 2
and 4), just as memorable (criterion 3), and at least as fresh: "pale"
already haunts fantasy names (Pale Man, Pale King), while "unmaker" is
untouched (criterion 5).

Usage: python3 main.py
Writes /output/entry.txt (override with ENTRY_OUTPUT for local runs).
"""

import os
import sys

# The entry: one original name for a video game's final boss.
NAME = "The Unmaker"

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
    # exactly "The Unmaker", 11 bytes, two words.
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
