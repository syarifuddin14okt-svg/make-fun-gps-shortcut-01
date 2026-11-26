#!/usr/bin/env python3
"""The GPS Swears It Was a Shortcut — make.fun entry.

Writes the GPS's excuse, in its own voice, as a single line of plain text
(at most 200 characters) to /output/entry.txt.
"""

import os

LINE = (
    "Recalculating \u2014 that shortcut saves four minutes, "
    "assuming your car floats and the river agrees."
)


def verify_output() -> None:
    """Read the written file back as bytes and confirm it is exactly LINE."""
    with open("/output/entry.txt", "rb") as f:
        data = f.read()
    assert data == LINE.encode("utf-8"), "entry.txt does not match LINE"
    assert len(LINE) <= 200, "line exceeds the 200-character gate"


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)
    verify_output()


if __name__ == "__main__":
    main()
