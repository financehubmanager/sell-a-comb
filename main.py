#!/usr/bin/env python3
"""Sell a Comb to a Bald Man in One Line — make.fun entry (program/v1).

Writes a single sales line to /output/entry.txt. Deterministic, Python
stdlib only: no network, no clock, no randomness, no environment reads.
"""

import os
import stat

TEXT = (
    "A hearing aid, $89, for the bat who hears a moth blink at 40 feet. "
    "He bought it to finally hear what the owls say about him."
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    out_dir = os.path.dirname(OUTPUT_PATH)
    os.makedirs(out_dir, exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(TEXT)
    os.chmod(OUTPUT_PATH, stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH)


if __name__ == "__main__":
    main()
