#!/usr/bin/env python3
"""Last Slice, One Line — a one-line entry for make.fun.

Writes the entry, in the voice of the last slice of pizza nobody took,
to /output/entry.txt.
"""
import os

ENTRY = "Six slices gone by 8 p.m., and I'm the one you saved for 'later' \u2014 later is a dark fridge, and I am now the box's landlord."


assert 1 <= len(ENTRY) <= 140, "entry over the competition's 140-character cap"


def main():
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
