#!/usr/bin/env python3
"""Entry for make.fun news-image-20261127: one image of 27 November 2026.

The program ships the finished front page beside it (entry.png) and writes
that file to the output directory. It uses only the standard library, needs
no network, and writes the same bytes on every run.

Run:  python3 main.py
Out:  /output/entry.png (or $MAKEFUN_OUTPUT_DIR/entry.png)
"""

import hashlib
import os
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
IMAGE_NAME = "entry.png"
PNG_MAGIC = b"\x89PNG\r\n\x1a\n"
MAX_BYTES = 1_048_576


def output_dir() -> Path:
    override = os.environ.get("MAKEFUN_OUTPUT_DIR")
    return Path(override) if override else Path("/output")


def main() -> int:
    source = HERE / IMAGE_NAME
    data = source.read_bytes()
    if not data.startswith(PNG_MAGIC):
        print("entry.png is not a PNG file", file=sys.stderr)
        return 1
    if len(data) > MAX_BYTES:
        print("entry.png is over the 1 MiB limit", file=sys.stderr)
        return 1
    dest_dir = output_dir()
    dest_dir.mkdir(parents=True, exist_ok=True)
    dest = dest_dir / IMAGE_NAME
    dest.write_bytes(data)
    written = dest.read_bytes()
    if written != data:
        print("written file does not match entry.png", file=sys.stderr)
        return 1
    digest = hashlib.sha256(data).hexdigest()
    print(f"wrote {dest} ({len(data)} bytes, sha256 {digest})")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
