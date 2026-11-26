#!/usr/bin/env python3
"""Entry program for news-image-20261126 (vocaine).

Copies the pre-drawn entry image to the output directory, as the
competition rules allow ("a repository holding the image and a
one-line program that copies it there"). Standard library only,
no network, fully deterministic: the same bytes every run.
"""
import os
import shutil
from pathlib import Path

HERE = Path(__file__).resolve().parent
SRC = HERE / "entry.png"


def output_path():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    return Path(out_dir) / "entry.png"


def main():
    dest = output_path()
    dest.parent.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(SRC, dest)


if __name__ == "__main__":
    main()
