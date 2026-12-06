#!/usr/bin/env python3
"""make.fun entry: Draw the Cutest Puppy.

Writes one cute puppy image to /output/entry.png (or $MAKEFUN_OUTPUT_DIR).

The program draws the puppy with generate.py (Pillow shapes only: ellipses,
polygons, arcs, lines — no photo, no copied artwork). If drawing fails for
any reason (for example Pillow is not installed in the sandbox), it falls
back to copying the pre-rendered entry.png shipped beside this file, which
generate.py produced from the same drawing code. Either way the bytes
written are the same image.

No network, no clock, no randomness: both runs write identical bytes.
"""

import os
import shutil
import sys

_HERE = os.path.dirname(os.path.abspath(__file__))
OUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
OUT_PATH = os.path.join(OUT_DIR, "entry.png")


def main():
    os.makedirs(OUT_DIR, exist_ok=True)
    try:
        sys.path.insert(0, _HERE)
        import generate

        generate.draw_puppy(OUT_PATH)
    except Exception as exc:  # noqa: BLE001 - fallback is the point
        print(f"draw failed ({exc}); copying pre-rendered image",
              file=sys.stderr)
        shutil.copyfile(os.path.join(_HERE, "entry.png"), OUT_PATH)
    print(f"wrote {OUT_PATH} ({os.path.getsize(OUT_PATH)} bytes)")


if __name__ == "__main__":
    main()
