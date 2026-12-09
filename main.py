#!/usr/bin/env python3
"""Best Excuse Wins — writes one deadline excuse line to /output/entry.txt.

Deterministic: no clock, no randomness, no network. One fixed line.
Gate: 1-140 characters; this line is 129 characters / 131 bytes UTF-8.
"""
import os

LINE = "Sorry I missed the deadline — I finished at 11:58, then spent two hours proving I'm not a robot to my own computer, and I failed."

def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)

if __name__ == "__main__":
    main()
