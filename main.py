#!/usr/bin/env python3
"""The Router Confesses - make.fun entry.

Writes a single one-line excuse from a home Wi-Fi router for dropping
the connection at the climax of a movie, to /output/entry.txt.

Pure Python standard library. Deterministic: the same line every run.
"""

import os

LINE = (
    "Sorry - I fainted the second the killer's face appeared: "
    "my lights blinked twice, my password changed itself, "
    "and honestly, I couldn't handle the truth."
)


def main():
    line = LINE.strip()
    assert "\n" not in line, "entry must be a single line"
    assert 1 <= len(line) <= 200, "entry must be 1-200 characters, got %d" % len(line)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(line + "\n")


if __name__ == "__main__":
    main()
