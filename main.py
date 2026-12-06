#!/usr/bin/env python3
"""Call the Bitcoin number — a one-line entry for make.fun.

Writes one definite Bitcoin price for 00:00 UTC on 8 December 2026,
plus one sentence of reasoning, to /output/entry.txt.
"""
import os

ENTRY = "$44,750. Traders square up ahead of the Dec 9 Fed decision, so Bitcoin pins above the $43,717 Sunday print and below the $45,028 Dec 5 close, with the $40,833 wick as the floor."


assert 1 <= len(ENTRY) <= 280, "entry over the competition's 280-character cap"


def main():
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
