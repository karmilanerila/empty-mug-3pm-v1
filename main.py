#!/usr/bin/env python3
"""Write the empty mug's 3 PM text to /output/entry.txt."""

import os

LINE = (
    "Since 9 AM I've been a coaster with a handle. It's 3 PM on your "
    "desk \u2014 refill me and promote me back to mug."
)


def main() -> None:
    # Official gate: UTF-8 text of 1 to 160 characters, not only whitespace.
    assert 1 <= len(LINE) <= 160 and "\n" not in LINE and LINE.strip()
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    if not os.path.isdir(out_dir):
        out_dir = "."
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(LINE)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
