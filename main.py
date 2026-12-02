#!/usr/bin/env python3
"""Entry generator: adulthood, reviewed in one sentence.

The line is a one-star store review of being an adult: the back now
hurts from sleeping, the very thing that used to cure everything.
Specific, painfully honest, in the buyer's complaint voice.

Writes the exact entry text to entry.txt in MAKEFUN_OUTPUT_DIR
(fallback /output). Stdlib only, no network, no clock, no local
module imports, no Pillow, no fonts.
"""

import os

ENTRY = "Would not recommend: my back now hurts from sleeping, which used to be the cure for everything."

# Output path: honour the harness-provided directory when present, so
# the kit runner and the grading sandbox both receive entry.txt in
# the directory they read; fall back to /output for a local run.
OUTPUT_FILE = os.path.join(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"), "entry.txt")


def main():
    # Gate: entry must be UTF-8 text of 1-160 chars, a single clean
    # line, one sentence, at most 25 words. Length is checked before
    # any file is written so a bad entry fails loudly instead of
    # producing bad output.
    if not 1 <= len(ENTRY) <= 160:
        raise SystemExit("entry length out of gate: %d chars" % len(ENTRY))
    if len(ENTRY.split()) > 25:
        raise SystemExit("entry over 25 words: %d" % len(ENTRY.split()))
    if ENTRY.strip() != ENTRY or "\n" in ENTRY:
        raise SystemExit("entry must be a single clean line")
    # Judge criterion: one line, one sentence — no second sentence
    # doing the work for it.
    if ENTRY.count(".") != 1:
        raise SystemExit("entry must be exactly one sentence")
    os.makedirs(os.path.dirname(OUTPUT_FILE), exist_ok=True)
    with open(OUTPUT_FILE, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
