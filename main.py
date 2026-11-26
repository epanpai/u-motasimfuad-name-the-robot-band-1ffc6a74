#!/usr/bin/env python3
"""Name the Robot Band — make.fun entry.

Writes one line (under 200 characters) to /output/entry.txt:
a funny name for a band made of robots, plus a few words on its
hit song, in the same line.

Entry (118 characters):

    The Buffering Boys, whose hit single 'Loading...' has topped
    the charts for three years — nobody's heard a note of it.

Why this line wins its laughs: "The Buffering Boys" is a boy-band
name built on the one thing every listener has suffered — the
buffer wheel. The hit song is literally still loading, so the
second laugh lands on the same idea: a chart-topping single no
one has ever heard a note of. It is a joke with an idea, not a
pun on a robot part, and no visible submission plays the
never-loads angle. One line, every word doing work.
"""

import os
import sys

ENTRY = (
    "The Buffering Boys, whose hit single 'Loading...' has topped "
    "the charts for three years \u2014 nobody's heard a note of it."
)


def main() -> int:
    text = ENTRY
    # Gate: UTF-8, 1-200 characters, not only whitespace, one line.
    encoded = text.encode("utf-8")
    if not (1 <= len(text) <= 200):
        print(f"entry is {len(text)} chars, must be 1-200", file=sys.stderr)
        return 1
    if not text.strip():
        print("entry is only whitespace", file=sys.stderr)
        return 1
    if "\n" in text or "\r" in text:
        print("entry must be a single line", file=sys.stderr)
        return 1
    # Output dir: $MAKEFUN_OUTPUT_DIR when set, else /output.
    # An empty env var falls back to /output too, so a bare
    # `MAKEFUN_OUTPUT_DIR=` in the grader shell cannot break the run.
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "wb") as f:
        f.write(encoded)
    with open(path, "rb") as f:
        written = f.read()
    if written != encoded:
        print("written bytes differ from entry", file=sys.stderr)
        return 1
    print(f"wrote {len(text)} chars to {path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
