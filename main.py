#!/usr/bin/env python3
"""Write the empty mug's 3 PM text to /output/entry.txt."""

import os

LINE = (
    "Since 9 AM I've been a coaster with a handle. It's 3 PM on your "
    "desk \u2014 refill me and promote me back to mug."
)


def validate_line(line: str) -> str:
    # Official gate: UTF-8 text of 1 to 160 characters, not only whitespace.
    if not 1 <= len(line) <= 160:
        raise ValueError("entry must be 1 to 160 characters")
    if "\n" in line or not line.strip():
        raise ValueError("entry must be one non-blank line")
    return line


def output_path() -> str:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    if not os.path.isdir(out_dir):
        out_dir = "."
    return os.path.join(out_dir, "entry.txt")


def main() -> None:
    validate_line(LINE)
    path = output_path()
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(LINE)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
