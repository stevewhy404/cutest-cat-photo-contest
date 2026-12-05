#!/usr/bin/env python3
"""Cutest Cat Photo Contest entry program (stdlib only).

Writes the pre-rendered illustration (entry.png, drawn at build time by
draw.py with Pillow) to $OUTPUT_DIR / $MAKEFUN_OUTPUT_DIR / /output as
entry.png. Deterministic: byte-identical output on every run.
"""
import os
import shutil
import sys


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, "entry.png")
    out_dir = (os.environ.get("OUTPUT_DIR")
               or os.environ.get("MAKEFUN_OUTPUT_DIR")
               or "/output")
    os.makedirs(out_dir, exist_ok=True)
    dst = os.path.join(out_dir, "entry.png")
    shutil.copyfile(src, dst)
    print("wrote", dst)


if __name__ == "__main__":
    main()
