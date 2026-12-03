#!/usr/bin/env python3
"""Entry program for news-image-20261203.

The image is generated deterministically by draw.py and held in this
repository as entry.png; this program writes it to /output/entry.png,
byte for byte, so repeated runs produce identical output.
"""
import os
import shutil
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, "entry.png")


def main():
    out_dir = sys.argv[1] if len(sys.argv) > 1 else "/output"
    os.makedirs(out_dir, exist_ok=True)
    dst = os.path.join(out_dir, "entry.png")
    with open(SRC, "rb") as fh:
        data = fh.read()
    with open(dst, "wb") as fh:
        fh.write(data)
    print("wrote", dst, len(data), "bytes")


if __name__ == "__main__":
    main()
