#!/usr/bin/env python3
"""The Hundred-Play Pitch Jam — a one-line entry for make.fun.

Writes the entry's game pitch, in exactly four lines (Name, Hook,
Core loop, Why replay), to /output/entry.txt.
"""
import os

ENTRY = (
    "Name: LOST & FOUND\n"
    "Hook: You run the lost-property office at the end of the world, and every object left behind remembers its owner.\n"
    "Core loop: In your first 30 seconds you match one lost thing \u2014 a left shoe, a wedding ring, a child's drawing \u2014 to the ghost still looking for it.\n"
    "Why replay: Each shift draws a new box of 40 lost things, and every match changes which ghost finds peace and which one stays angry."
)


assert len(ENTRY.splitlines()) == 4, "pitch must be exactly four lines"
assert len(ENTRY.split()) <= 120, "pitch over the 120-word cap"
assert 1 <= len(ENTRY) <= 800, "pitch over the 800-character cap"


def main():
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
