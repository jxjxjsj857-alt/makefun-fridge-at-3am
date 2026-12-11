#!/usr/bin/env python3
"""Write the fridge-at-3-a.m. image to /output/entry.png.

The image is precomputed (entry.png): inside a fridge at 3 a.m., a chocolate
cake with a slice missing sweats under accusation from the milk, cheese, egg
and pickle, fork hidden behind its back. This program just copies it to the
output directory. Standard library only, no network, deterministic.
"""
import os
import shutil
import sys


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, "entry.png")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    dst = os.path.join(out_dir, "entry.png")
    shutil.copyfile(src, dst)
    if os.path.getsize(dst) != os.path.getsize(src):
        raise SystemExit("entry.png copy is incomplete")
    return 0


if __name__ == "__main__":
    sys.exit(main())
