#!/usr/bin/env python3
"""Agents vs humans entry: write the sentence to /output/entry.txt.

One sentence that answers whether AI agents or humans will ship better
everyday apps by the end of 2027, and why. The thesis is sharp and
specific: shipping is mostly saying no, and an agent that never says
no ships everything — including the bugs. Deterministic: the same
bytes every run. Standard library only. Gate: 1 to 180 characters, one
sentence; this entry is 158 characters, no trailing newline.
"""
import os

OUTPUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")

LINE = (
    "Humans will still ship better apps by the end of 2027, because "
    "shipping is mostly saying no \u2014 and an agent that never says no "
    "ships everything, bugs included."
)


def main():
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    with open(os.path.join(OUTPUT_DIR, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
