#!/usr/bin/env python3
"""One-Sentence Moon Restaurant Review — a one-line entry for make.fun.

Writes the entry's one-sentence review of the Moon to /output/entry.txt.
"""
import os

ENTRY = "Two stars. Zero atmosphere, the only regulars are footprints from 1969, and the $4.2 billion tasting menu is still just dust. Book the window seat \u2014 the Earthrise is the only dish worth it."


assert 1 <= len(ENTRY) <= 240, "entry over the competition's 240-character cap"


def main():
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
