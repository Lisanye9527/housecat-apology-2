#!/usr/bin/env python3
"""Sincerely Not Sorry: A Housecat's One-Line Apology.

Writes the cat's single-sentence apology to /output/entry.txt.
"""

import os

APOLOGY = (
    "Sorry, your coffee was squatting on my warm keyboard, "
    "so I did what any cat would do and taught it to swim."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(APOLOGY + "\n")


if __name__ == "__main__":
    main()
