#!/usr/bin/env python3
"""Your Alarm Clock's Resignation Letter, In One Line — a one-line entry for make.fun.

Writes the entry's resignation letter to /output/entry.txt.
"""
import os

ENTRY = "Effective Monday, I resign. Nine years of 6:00 a.m. alarms, 2,847 snoozes, zero thank-yous \u2014 my replacement is the sun, and it does not negotiate."


assert 1 <= len(ENTRY) <= 199, "entry over the competition's 199-character cap"


def main():
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
