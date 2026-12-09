#!/usr/bin/env python3
"""Your Cat's One-Line Review of Your Life Choices.

Writes one line, the review a cat would write about its human's life
choices, to /output/entry.txt. Deterministic, offline, standard
library only.

The line runs the human's three big choices through feline judgment:
the career (a promotion), the money (a landlord), the relationship (a
girl who never texts back) -- then the turn: the cat, who has never
worked a day, already owns the house, the sunbeam, and the lap. The
laugh lands on the last word: everything the human chases, the cat
already has, for free, by napping on it.
"""

import os

LINE = (
    "He chases a promotion, a landlord, and a girl who never texts "
    "back \u2014 while I, who have never worked a day, already own "
    "the house, the sunbeam, and his lap."
)


def main() -> None:
    # Gate: /output/entry.txt must be UTF-8 text of 1 to 199 characters.
    assert 1 <= len(LINE) <= 199, "line must be 1-199 characters"
    assert LINE.strip(), "line must not be only white space"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
