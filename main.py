"""news-image-20261203 v2 entry: copy the bundled image to /output/entry.png.

Deterministic: the output is a byte-for-byte copy of the bundled entry.png.
Stdlib only.
"""

import os
import shutil

# Paths: the image is bundled beside this file; the grader reads /output/entry.png.
HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, "entry.png")
OUT_DIR = "/output"
OUT = os.path.join(OUT_DIR, "entry.png")


def main() -> None:
    os.makedirs(OUT_DIR, exist_ok=True)
    shutil.copyfile(SRC, OUT)


if __name__ == "__main__":
    main()
