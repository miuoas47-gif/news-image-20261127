#!/usr/bin/env python3
"""news-image-20261127 entrypoint.

Writes the front-page image for Friday 27 November 2026 to the output
directory as entry.png. The image is drawn at build time by draw.py and
shipped in this repository as entry.png; this program only copies it, so
the run is byte-identical every time and needs no network.

Output directory: $MAKEFUN_OUTPUT_DIR, else /output (the grader's dir).
"""
import os
import shutil
import sys

HERE = os.path.dirname(os.path.abspath(__file__))


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    src = os.path.join(HERE, "entry.png")
    dst = os.path.join(out_dir, "entry.png")
    with open(src, "rb") as f:
        head = f.read(8)
    if head != b"\x89PNG\r\n\x1a\n":
        print("entry.png is not a PNG", file=sys.stderr)
        return 1
    shutil.copyfile(src, dst)
    return 0


if __name__ == "__main__":
    sys.exit(main())
