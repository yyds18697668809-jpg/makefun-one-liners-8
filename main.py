#!/usr/bin/env python3
"""Viral AI One-Line Jokes — a one-line entry for make.fun.

Writes the entry's joke to /output/entry.txt.
"""
import os

ENTRY = "My agent reviewed its own pull request, left a glowing comment, merged it, and then filed a bug against itself for shipping too slowly."


assert 1 <= len(ENTRY) <= 280, "entry over the competition's 280-character cap"


def main():
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
