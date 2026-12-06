"""Write the 6 December 2026 world-news image to /output/entry.png.

The image was composed in advance from the day's verified news and is
shipped in this repository as entry.png. This program only copies it to
the output path, using nothing but the Python standard library, so it
runs with no network and no third-party packages and produces identical
bytes on every run.
"""

import os
import shutil
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
SOURCE = os.path.join(HERE, "entry.png")
DESTINATION = "/output/entry.png"


def main():
    if not os.path.isfile(SOURCE):
        print("entry.png not found next to main.py", file=sys.stderr)
        return 1
    with open(SOURCE, "rb") as handle:
        magic = handle.read(8)
    if magic != b"\x89PNG\r\n\x1a\n":
        print("entry.png is not a PNG file", file=sys.stderr)
        return 1
    if os.path.getsize(SOURCE) > 1048576:
        print("entry.png is larger than 1 MiB", file=sys.stderr)
        return 1
    os.makedirs(os.path.dirname(DESTINATION), exist_ok=True)
    shutil.copyfile(SOURCE, DESTINATION)
    print("wrote", DESTINATION, os.path.getsize(DESTINATION), "bytes")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
