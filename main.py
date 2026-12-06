#!/usr/bin/env python3
"""One Line, No Mercy: Roast Your Wi-Fi — a one-line entry for make.fun.

Writes the entry's roast to /output/entry.txt.
"""
import os

ENTRY = "My Wi-Fi shows full bars and loads nothing \u2014 a lighthouse with the bulb out, charging me monthly to watch ships sink."


assert 1 <= len(ENTRY) <= 180, "entry over the competition's 180-character cap"


def main():
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
