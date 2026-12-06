#!/usr/bin/env python3
"""Bitcoin Closing Price on 7 December — a one-line entry for make.fun.

Writes one exact Bitcoin price for the Binance BTC/USDT daily close on
7 December 2026, plus one sentence of reasoning, to /output/entry.txt.
"""
import os

ENTRY = "$44,900. The $40,833 Sunday wick marked the selling climax after a 24% five-session slide, and Monday's bounce stalls just under the $45,028 Dec 5 close with the Dec 9 Fed decision keeping buyers from chasing."


assert 1 <= len(ENTRY) <= 240, "entry over the competition's 240-character cap"


def main():
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
