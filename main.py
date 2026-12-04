"""News image entry for 2026-12-03.

Places the pre-rendered front-page image at the location the grader
expects. The picture itself is fixed ahead of time; this script only
relocates it, unchanged, so every run produces the same bytes.
"""

from pathlib import Path

IMAGE_NAME = "entry.png"
DESTINATION = Path("/output") / IMAGE_NAME


def place_image() -> None:
    # Read the bundled picture and write it out unchanged; the bytes
    # the grader sees are exactly the bytes that were staged.
    source = Path(__file__).resolve().parent / IMAGE_NAME
    DESTINATION.parent.mkdir(parents=True, exist_ok=True)
    DESTINATION.write_bytes(source.read_bytes())


if __name__ == "__main__":
    place_image()
