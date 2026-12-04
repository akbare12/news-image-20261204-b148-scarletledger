#!/usr/bin/env python3
"""Scarlet Ledger entrypoint: copy the rendered entry.png to the output dir.

Stdlib only - the grader installs nothing. The image is rendered at build
time by gen.py (PIL) and committed beside this file.
"""
import os
import shutil


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, "entry.png")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "out")
    os.makedirs(out_dir, exist_ok=True)
    dst = os.path.join(out_dir, "entry.png")
    # Byte-identical on every run: a plain copy of the committed image.
    shutil.copyfile(src, dst)


if __name__ == "__main__":
    main()
