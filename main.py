#!/usr/bin/env python3
"""One Egg, One Seriously Upgraded Breakfast.

One plain-text line under 180 characters: a grated-potato nest is
the single smart addition, turning one egg into hash browns and a
fried egg in one pan. Writes entry.txt to $MAKEFUN_OUTPUT_DIR if
set, else /output.
"""

import os
import sys

LINE = (
    "Press a handful of grated potato into a buttery, sizzling nest, "
    "crack one egg into its center and lid-steam: crisp, salty "
    "hash-brown edges, a jammy yolk, breakfast in one pan."
)


def main():
    # Task gate: one plain-text line, under 180 characters.
    assert 1 <= len(LINE) < 180 and LINE.strip() and "\n" not in LINE
    assert "#" not in LINE and "http" not in LINE
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())
