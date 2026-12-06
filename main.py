#!/usr/bin/env python3
"""Gold or Bitcoin: One Line, One Year Out — a one-line entry for make.fun.

Writes the entry's pick and reasoning to /output/entry.txt.
"""
import os

ENTRY = "Gold. At $3,795 it is up 1.7% today while Bitcoin is down 50% in a year; gold's worst 60 days cost 9%, Bitcoin's cost 41%."


assert 1 <= len(ENTRY) <= 140, "entry over the competition's 140-character cap"


def main():
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
