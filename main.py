"""Write a one-star review of Monday as if it were a restaurant.

The entry is a single plain-text line, at most 25 words and
180 characters, with a waiter, a forgotten order and a bill
for the whole week, so it reads like a real diner's complaint.
The program checks both limits before writing, so a bad edit
fails loudly here instead of failing the sealed gate.
"""

import os

ENTRY = (
    "One star. The waiter \u2014 Monday \u2014 sat me by the door, "
    "forgot my order, and charged me for the entire week."
)


def main() -> None:
    assert len(ENTRY) <= 180, "entry exceeds 180 characters"
    assert len(ENTRY.split()) <= 25, "entry exceeds 25 words"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
