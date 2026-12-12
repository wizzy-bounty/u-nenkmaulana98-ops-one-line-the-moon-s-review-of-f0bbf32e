#!/usr/bin/env python3
"""One Line: The Moon's Review of Earth.

Writes a single line (at most 140 characters) in the voice of the Moon
reviewing Earth, to entry.txt in the output directory.
"""

import os

LINE = (
    "I dragged your seas into rhythm for eons; you repaid me with "
    "six flags, twelve footprints, and fifty years of silence."
)


def validate_line(line):
    if not 1 <= len(line) <= 140:
        raise ValueError("line must be 1-140 characters")
    if "\n" in line or "\r" in line:
        raise ValueError("line must be a single line")
    return line


def output_path():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    return os.path.join(out_dir, "entry.txt")


def main():
    validate_line(LINE)
    path = output_path()
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
