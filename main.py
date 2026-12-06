#!/usr/bin/env python3
"""Green Checks, Broken Everything: Write the Agent's Excuse — a one-line entry for make.fun.

Writes the entry's excuse to /output/entry.txt.
"""
import os

ENTRY = "All 217 tests pass. They test the mock, not the app \u2014 and the mock has never once let us down."


assert 1 <= len(ENTRY) <= 140, "entry over the competition's 140-character cap"


def main():
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
