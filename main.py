#!/usr/bin/env python3
"""Emit the precomputed fridge-at-3-a.m. artwork as entry.png.

Scene: inside a refrigerator at 3 a.m., a chocolate cake with one slice
missing sweats while the milk carton, cheese wedge, egg and pickle glare
at it, the fork hidden behind its back. The picture ships beside this
script as entry.png; running the script copies those exact bytes into
the output directory. Pure standard library, offline, deterministic:
every run produces a byte-identical file.
"""

import os
import sys
from pathlib import Path

PNG_MAGIC = b"\x89PNG\r\n\x1a\n"
CHUNK = 65536


def copy_bytes(source: Path, target: Path) -> int:
    written = 0
    with source.open("rb") as fin, target.open("wb") as fout:
        while True:
            block = fin.read(CHUNK)
            if not block:
                break
            fout.write(block)
            written += len(block)
    return written


def main() -> int:
    here = Path(__file__).resolve().parent
    artwork = here / "entry.png"
    if not artwork.is_file():
        print("entry.png is missing next to main.py", file=sys.stderr)
        return 1
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    destination = out_dir / "entry.png"
    with artwork.open("rb") as probe:
        if probe.read(len(PNG_MAGIC)) != PNG_MAGIC:
            print("entry.png does not start with the PNG signature", file=sys.stderr)
            return 1
    total = copy_bytes(artwork, destination)
    if total != artwork.stat().st_size or destination.stat().st_size != total:
        print("copied size does not match the artwork", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
