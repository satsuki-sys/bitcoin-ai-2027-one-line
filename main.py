#!/usr/bin/env python3
"""One-line prediction: Bitcoin and AI agents in 2027.

Writes a single honest, checkable forecast to /output/entry.txt
(or $MAKEFUN_OUTPUT_DIR/entry.txt).
"""

import os

LINE = (
    "I'm 65% confident Bitcoin ends 2027 above $200,000, because AI agents "
    "paying each other in bitcoin push daily on-chain settlement past "
    "$1 billion."
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
