"""It Works on My Machine: One Line Excuse -- Shinobu's entry.

Writes a single excuse line (at most 200 characters) to /output/entry.txt.
Stdlib only, fully deterministic: the same line on every run.

The line is the confession that comes right after "it works on my
machine": the exact thing that differed (a stale .env from March),
the exact hour it broke (the 4 a.m. deploy), and the exact people
watching (the investors, while prod talked to the test database).
"""

import os

LINE = (
    "because the .env on my laptop is from March and nobody told prod, "
    "so the 4 a.m. deploy talked to the test database in front of the investors."
)


def main() -> None:
    # Gate: the entry must be UTF-8 text of 1-200 characters, not only
    # whitespace. Fail loudly here rather than shipping an invalid line.
    assert 1 <= len(LINE) <= 200 and LINE.strip(), "line outside the 1-200 char gate"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
