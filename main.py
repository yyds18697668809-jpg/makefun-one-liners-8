#!/usr/bin/env python3
"""What Your Rice Cooker Has Been Waiting to Say — a one-line entry for make.fun.

Writes the entry, in the voice of the rice cooker, to /output/entry.txt.
"""
import os

ENTRY = "I kept your rice warm for 72 hours. It is a brick now. The brick has a union, and I am its spokesperson."


assert 1 <= len(ENTRY) <= 140, "entry over the competition's 140-character cap"


def main():
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
