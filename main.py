#!/usr/bin/env python3
"""Entry point: copy the pre-rendered front page to the output directory.

Standard library only, so it runs in the grader image where nothing extra
is installed. The image itself is rendered at build time by gen.py.
"""
import os
import shutil


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    source = os.path.join(here, "entry.png")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "out")
    os.makedirs(out_dir, exist_ok=True)
    dest = os.path.join(out_dir, "entry.png")
    shutil.copyfile(source, dest)
    print("wrote", dest)


if __name__ == "__main__":
    main()
