#!/usr/bin/env python3
"""news-image-20261129 entrypoint.

The Daily Ledger: a 1024x1024 broadsheet summing up the world news of
Sunday 29 November 2026 in one image. The image is drawn by render.py in
this repository and shipped as entry.png; this program copies it to the
output directory byte for byte, identically on every run.

Run locally with: mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
"""

import os
import shutil
import struct
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, "entry.png")
MAX_BYTES = 1048576
MAX_SIDE = 1024


def png_size(path):
    """Width and height from a PNG IHDR chunk, or None when not a PNG."""
    with open(path, "rb") as fh:
        head = fh.read(33)
    if len(head) < 33 or head[:8] != b"\x89PNG\r\n\x1a\n":
        return None
    if head[12:16] != b"IHDR":
        return None
    width, height = struct.unpack(">II", head[16:24])
    return width, height


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    dest = os.path.join(out_dir, "entry.png")
    shutil.copyfile(SRC, dest)
    size = os.path.getsize(dest)
    problems = []
    if size > MAX_BYTES:
        problems.append(f"entry.png is {size} bytes (max {MAX_BYTES})")
    dims = png_size(dest)
    if dims is None:
        problems.append("entry.png is not a PNG")
    elif dims[0] > MAX_SIDE or dims[1] > MAX_SIDE:
        problems.append(
            f"entry.png is {dims[0]}x{dims[1]} pixels (max {MAX_SIDE}x{MAX_SIDE})")
    for problem in problems:
        print(f"gate: {problem}", file=sys.stderr)
    if problems:
        return 1
    print(f"wrote {dest} ({size} bytes, {dims[0]}x{dims[1]})")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
