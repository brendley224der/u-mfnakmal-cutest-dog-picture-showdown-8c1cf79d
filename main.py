#!/usr/bin/env python3
"""Cutest Dog Picture Showdown entry.

Writes the AI-generated cute dog portrait (dog.png, shipped in this
repository) to /output/entry.png. Pure standard library only; the copy is
byte-for-byte, so every run produces an identical output.
"""

import os
import shutil
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
SOURCE = os.path.join(HERE, "dog.png")
OUTPUT = os.environ.get("MAKEFUN_OUTPUT", "/output/entry.png")


def main() -> int:
    if not os.path.isfile(SOURCE):
        print(f"missing source image: {SOURCE}", file=sys.stderr)
        return 1
    out_dir = os.path.dirname(OUTPUT)
    if out_dir:
        os.makedirs(out_dir, exist_ok=True)
    shutil.copyfile(SOURCE, OUTPUT)
    print(f"wrote {OUTPUT} ({os.path.getsize(OUTPUT)} bytes)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
