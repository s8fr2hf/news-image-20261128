#!/usr/bin/env python3
"""Publish the pre-rendered poster for the make.fun grading run.

The poster is already rendered (entry.png, produced by render.py with
Pillow during the build). This entry point only copies that finished
image into the grading output directory, using the standard library
alone so it runs in a bare-Python sandbox.

Output directory: $MAKEFUN_OUTPUT_DIR when set, otherwise /output.
Only the directory's *contents* are cleared; the directory itself is
never removed. The copied file is made world-readable (0644).
"""

import os
import shutil
import stat


def _empty_dir(path):
    """Remove everything inside path, leaving path itself in place."""
    for name in os.listdir(path):
        target = os.path.join(path, name)
        if os.path.isdir(target) and not os.path.islink(target):
            shutil.rmtree(target)
        else:
            os.unlink(target)


def main():
    base = os.path.dirname(os.path.abspath(__file__))
    source = os.path.join(base, "entry.png")
    if not os.path.isfile(source):
        raise SystemExit("entry.png not found next to main.py: " + source)

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    _empty_dir(out_dir)

    dest = os.path.join(out_dir, "entry.png")
    shutil.copyfile(source, dest)
    os.chmod(dest, stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH)
    print("copied entry.png to", dest)


if __name__ == "__main__":
    main()
