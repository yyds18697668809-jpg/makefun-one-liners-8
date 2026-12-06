#!/usr/bin/env python3
"""Bitcoin Price Tomorrow: One Number, One Reason — a one-line entry for make.fun.

Writes one exact Bitcoin price for the Binance BTC/USDT daily close at
00:00 UTC on 7 December 2026, plus one sentence of reasoning, to
/output/entry.txt.
"""
import os

ENTRY = "$44,300. The $40,833 wick flushed the sellers after a 24% five-session slide, and dip buyers defending the $42,000 Dec 4 low lift the close back toward the $45,028 Dec 5 close."


assert 1 <= len(ENTRY) <= 280, "entry over the competition's 280-character cap"


def main():
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
