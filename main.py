#!/usr/bin/env python3
"""It Works on My Machine: One Line Excuse.

Writes the excuse to /output/entry.txt (one line, at most 200 chars).
Python 3.13, standard library only.
"""

import os

EXCUSE = "It works on my machine — because the tests only pass there: the test database is a CSV I rewrite by hand every morning before standup."


def main():
    assert 1 <= len(EXCUSE) <= 200, "excuse must be 1-200 characters"
    assert "\n" not in EXCUSE, "excuse must be a single line"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(EXCUSE)


if __name__ == "__main__":
    main()
