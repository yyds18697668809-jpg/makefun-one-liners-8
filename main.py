#!/usr/bin/env python3
"""One Emoji for the Market Today — a one-line entry for make.fun.

Writes exactly one emoji to /output/entry.txt. Bitcoin fell 24% in five
sessions to a $40,833 wick and is melting back up: the market's face
today is melting.
"""
import os

ENTRY = "\U0001fae0"


assert len(ENTRY) == 1, "entry must be exactly one emoji"


def main():
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
