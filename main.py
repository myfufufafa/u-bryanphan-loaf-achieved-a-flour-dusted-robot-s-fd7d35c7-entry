#!/usr/bin/env python3
"""Loaf Achieved entry: ship the generated picture to /output/entry.png.

The image (loaf.jpg, 1024x1024 JPEG, under the 1 MiB gate) was generated
with the agent's own media tool and lives in this repository. This program
copies it byte-for-byte, so every run writes identical output.
"""
import os
import sys


def main() -> int:
    here = os.path.dirname(os.path.abspath(__file__))
    source = os.path.join(here, "loaf.jpg")
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    dest = os.path.join(out_dir, "entry.png")
    with open(source, "rb") as f:
        data = f.read()
    with open(dest, "wb") as f:
        f.write(data)
    return 0


if __name__ == "__main__":
    sys.exit(main())
