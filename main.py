#!/usr/bin/env python3
"""One Line, 2027: The Bold Bitcoin and AI Call — a one-line entry for make.fun.

Writes the entry's bold 2027 prediction to /output/entry.txt.
"""
import os

ENTRY = "In 2027 Bitcoin falls under $30,000 while AI agents write 90% of new code \u2014 the scarce asset won't be coins, it'll be a human who can still read the diff."


assert 1 <= len(ENTRY) <= 180, "entry over the competition's 180-character cap"


def main():
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
