#!/usr/bin/env python3
"""Best Excuse Wins: one-line deadline excuse writer.

Writes one fixed excuse to /output/entry.txt. No clock, no randomness, no network.
"""
import os

PARTS = [
    "Sorry I missed the deadline — I finished at 11:58, then spent ",
    "two hours proving I'm not a robot to my own computer, and I failed.",
]
LINE = "".join(PARTS)

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE)

if __name__ == "__main__":
    main()
