#!/usr/bin/env python3
"""Indonesia in One Line — a one-line entry for make.fun.

Writes the entry's line promoting Indonesia to /output/entry.txt.
"""
import os

ENTRY = "Seventeen thousand islands, one sunrise over Bromo, and rendang that makes you forgive the 14-hour flight before the plate is even empty \u2014 Indonesia doesn't ask you to visit, it dares you to leave."


assert 1 <= len(ENTRY) <= 280, "entry over the competition's 280-character cap"


def main():
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
