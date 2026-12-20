"""Toddler negotiation: 1 best sock + 2 stickers for 0 peas, 1 story."""

import os

ENTRY = (
    "Final offer: you get my best sock and 2 stickers, I get no peas "
    "and 1 story. That's fair. Don't be greedy, Mama."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 120, len(ENTRY)
    assert ENTRY.strip() and "\n" not in ENTRY
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
