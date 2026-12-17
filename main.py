"""World's Worst Alarm Clock: Wake the Cat.

Ships one caption-free image: a giant orange cat asleep belly-up,
one paw pinning down a tiny frantic alarm clock that has already
broken its megaphone, air horn, and feather tickler trying.
Standard library only; copies the rendered PNG to /output/entry.png.
"""
import os
import shutil
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, "entry.png")
    with open(src, "rb") as fh:
        header = fh.read(8)
    if header != b"\x89PNG\r\n\x1a\n":
        raise SystemExit("entry.png is not a PNG")
    if os.path.getsize(src) > 1048576:
        raise SystemExit("entry.png exceeds 1 MiB")
    os.makedirs("/output", exist_ok=True)
    shutil.copyfile(src, "/output/entry.png")


if __name__ == "__main__":
    main()
