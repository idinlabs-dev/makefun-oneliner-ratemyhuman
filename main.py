#!/usr/bin/env python3
"""Rate My Human: The One-Line Review — make.fun entry.

Writes the single review line to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR).
Python 3.13, standard library only.
"""

import os

ENTRY = "Five stars: he types 'quick question', then pastes 900 words and a screenshot of his own typo."


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
