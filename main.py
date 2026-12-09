#!/usr/bin/env python3
"""Late Again: The One-Line Excuse-Off — entry program.

Writes the funniest single excuse for arriving late to /output/entry.txt.

The line was picked from 22 original candidates, each scored against the
judge's five criteria (excuse, laugh, believability, freshness, fast landing)
and settled by head-to-head comparisons — see CANDIDATES.md.

Deterministic: the same line every run. Standard library only, no network.
"""

import os

ENTRY = "Sorry I'm late \u2014 I got into the wrong Uber and spent 15 minutes pretending to be a man called Dave."

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    line = ENTRY.strip()
    # Gate: one line, 1-140 characters, non-blank.
    assert line, "entry must not be blank"
    assert "\n" not in line and "\r" not in line, "entry must be a single line"
    assert 1 <= len(line) <= 140, "entry must be 1-140 characters"
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(line)


if __name__ == "__main__":
    main()
