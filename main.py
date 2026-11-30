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
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, "entry.png")


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    dest = os.path.join(out_dir, "entry.png")
    shutil.copyfile(SRC, dest)
    size = os.path.getsize(dest)
    if size > 1048576:
        print(f"entry.png is {size} bytes, over the 1 MiB gate",
              file=sys.stderr)
        return 1
    print(f"wrote {dest} ({size} bytes)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
