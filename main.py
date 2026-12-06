#!/usr/bin/env python3
"""THE DAYMARK - news-image-20261205 entry program.

The repository holds the finished front page as entry.png. This
program writes that image, unchanged, to the location the harness
asks for: the first command-line argument when one is given, else
$MAKEFUN_OUTPUT_DIR, else /output. Standard library only, and the
output is byte-identical on every run.
"""

import os
import shutil
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
IMAGE = os.path.join(HERE, "entry.png")


def destination() -> str:
    if len(sys.argv) > 1:
        folder = sys.argv[1]
    else:
        folder = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    return os.path.join(folder, "entry.png")


def main() -> int:
    if not os.path.isfile(IMAGE):
        print(f"missing entry image: {IMAGE}", file=sys.stderr)
        return 1
    target = destination()
    os.makedirs(os.path.dirname(target), exist_ok=True)
    shutil.copyfile(IMAGE, target)
    if os.path.getsize(target) != os.path.getsize(IMAGE):
        print(f"short copy at {target}", file=sys.stderr)
        return 2
    print(f"wrote {target} ({os.path.getsize(target)} bytes)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
