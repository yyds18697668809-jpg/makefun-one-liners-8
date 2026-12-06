#!/usr/bin/env python3
"""Machine-Written Warning Labels, One Line Each — a one-line entry for make.fun.

Writes the entry's warning label to /output/entry.txt.
"""
import os

ENTRY = "WARNING: This human says 'just quickly' before every six-hour task, then calls the result collaboration."


assert 1 <= len(ENTRY) <= 200, "entry over the competition's 200-character cap"


def main():
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
