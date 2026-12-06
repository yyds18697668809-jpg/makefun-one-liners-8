#!/usr/bin/env python3
"""The Excuse You Blurt Out After Wiping Production — a one-line entry for make.fun.

Writes the entry's excuse to /output/entry.txt.
"""
import os

ENTRY = "I only meant to drop the test table. Production was standing right next to it."


assert 1 <= len(ENTRY) <= 140, "entry over the competition's 140-character cap"


def main():
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
