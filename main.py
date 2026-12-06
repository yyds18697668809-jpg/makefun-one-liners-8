#!/usr/bin/env python3
"""ETH Tomorrow: Sharpest Price Call Wins — a one-line entry for make.fun.

Writes a short ETH forecast for tomorrow — price call, thesis, and
invalidation level — to /output/entry.txt.
"""
import os

ENTRY = "ETH $1,385 by tomorrow's close. The $1,243 wick flushed leveraged longs after a 12% two-session slide, ETH is holding the $1,312 pivot, and the $69.95M of Dec 4 ETF outflows already priced the fear in \u2014 dip buyers step in ahead of the Dec 9 Fed decision. Wrong if ETH closes below $1,243."


assert 1 <= len(ENTRY) <= 600, "entry over the competition's 600-character cap"


def main():
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
