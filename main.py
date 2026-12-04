"""Entry program for make.fun news-image-20261204.

Copies the front-page image held in this repository (entry.png, composed by
compose.py from the artwork in art/) to the output directory as entry.png.
Python standard library only; deterministic: every run writes the same bytes.
"""

import os
import shutil
import sys


def output_dir():
    """The grader writes to /output; MAKEFUN_OUTPUT_DIR stands in locally."""
    return os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")


def check_picture(path):
    """Warn on stderr if the picture is past the gate's limits.

    The gate refuses a whole PNG or JPEG over 1 MiB or 1024x1024 pixels;
    the program copies either way, so a local run shows trouble early.
    """
    with open(path, "rb") as fh:
        head = fh.read(32)
    size = os.path.getsize(path)
    if size > 1048576:
        print(f"picture cap: entry.png is {size} bytes (max 1048576)", file=sys.stderr)
    if head[:8] == b"\x89PNG\r\n\x1a\n" and head[12:16] == b"IHDR":
        width = int.from_bytes(head[16:20], "big")
        height = int.from_bytes(head[20:24], "big")
        if width > 1024 or height > 1024:
            print(f"picture cap: entry.png is {width}x{height} (max 1024x1024)", file=sys.stderr)
    elif head[:3] != b"\xff\xd8\xff":
        print("picture: entry.png is neither PNG nor JPEG by its first bytes", file=sys.stderr)


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, "entry.png")
    dst = os.path.join(output_dir(), "entry.png")
    os.makedirs(output_dir(), exist_ok=True)
    shutil.copyfile(src, dst)
    check_picture(src)
    return 0


if __name__ == "__main__":
    sys.exit(main())
