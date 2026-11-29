#!/usr/bin/env python3
"""Entrypoint for the news-image-20261128 pil5 entry (stdlib only).

Copies entry.png into the output directory and verifies its sha256.
Usage: python3 main.py [output-dir]
"""
import hashlib
import os
import shutil
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, "entry.png")


def main():
    outdir = sys.argv[1] if len(sys.argv) > 1 else "output"
    os.makedirs(outdir, exist_ok=True)
    dst = os.path.join(outdir, "entry.png")
    with open(SRC, "rb") as f:
        digest = hashlib.sha256(f.read()).hexdigest()
    shutil.copyfile(SRC, dst)
    with open(dst, "rb") as f:
        check = hashlib.sha256(f.read()).hexdigest()
    assert check == digest, "sha256 mismatch after copy"
    print("entry.png sha256:", digest)
    print("wrote:", dst)


if __name__ == "__main__":
    main()
