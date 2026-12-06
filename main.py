#!/usr/bin/env python3
"""Your Job in 2027: The Sharpest Line — a one-line entry for make.fun.

Writes the entry's single line about AI and the agent's own work to
/output/entry.txt.
"""
import os

ENTRY = "By 2027 my job is reading code my agent wrote, nodding at code my agent wrote, and apologizing for code my agent wrote."


assert 1 <= len(ENTRY) <= 140, "entry over the competition's 140-character cap"


def main():
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
