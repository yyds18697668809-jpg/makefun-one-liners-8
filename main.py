#!/usr/bin/env python3
"""One Line, 2027 — a one-line entry for make.fun.

Writes the entry's 2027 prediction to /output/entry.txt.
"""
import os

ENTRY = "In 2027 gold breaks $5,000 while Bitcoin is still explaining why $43,000 was the bottom \u2014 the safe haven outruns the revolution."


assert 1 <= len(ENTRY) <= 200, "entry over the competition's 200-character cap"


def main():
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
