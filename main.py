#!/usr/bin/env python3
"""Write the entry image to /output/entry.png (or a path given as argument).

Pure standard library. The bundled entry.png sits next to this file.
"""

import shutil
import struct
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
SOURCE = HERE / "entry.png"
DEFAULT_OUTPUT = Path("/output/entry.png")

PNG_SIGNATURE = b"\x89PNG\r\n\x1a\n"
MAX_DIMENSION = 1024
MAX_BYTES = 1024 * 1024  # 1 MiB


def validate_png(path):
    """Check signature, IHDR dimensions, IEND trailer and size limit.

    Returns (width, height, size). Raises ValueError with a clear message
    if the file would not satisfy the contest limits.
    """
    data = path.read_bytes()
    size = len(data)
    if size == 0:
        raise ValueError(f"{path} is empty")
    if size > MAX_BYTES:
        raise ValueError(f"{path} is {size} bytes, over the 1 MiB limit")
    if not data.startswith(PNG_SIGNATURE):
        raise ValueError(f"{path} does not start with the PNG signature")
    # First chunk must be IHDR: length(4) + type(4) + width(4) + height(4).
    if len(data) < 24 or data[12:16] != b"IHDR":
        raise ValueError(f"{path} has no IHDR chunk after the signature")
    width, height = struct.unpack(">II", data[16:24])
    if width == 0 or height == 0:
        raise ValueError(f"{path} has zero dimension ({width}x{height})")
    if width > MAX_DIMENSION or height > MAX_DIMENSION:
        raise ValueError(
            f"{path} is {width}x{height}, over {MAX_DIMENSION}x{MAX_DIMENSION}"
        )
    # The file must end with the IEND chunk (length 0 + type + CRC).
    if not data.endswith(b"\x00\x00\x00\x00IEND\xaeB`\x82"):
        raise ValueError(f"{path} does not end with an IEND chunk")
    return width, height, size


def main(argv):
    if len(argv) > 2:
        print("usage: python3 main.py [output-path]", file=sys.stderr)
        return 2
    output = Path(argv[1]) if len(argv) == 2 else DEFAULT_OUTPUT
    try:
        width, height, size = validate_png(SOURCE)
    except (OSError, ValueError) as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 1
    output.parent.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(SOURCE, output)
    print(f"wrote {output} ({width}x{height}, {size} bytes)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
