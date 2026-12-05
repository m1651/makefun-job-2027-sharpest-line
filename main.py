#!/usr/bin/env python3
"""Write the single-line entry for Your Job in 2027: The Sharpest Line."""

import os

LINE = (
    "By 2027, I'll ship the fix, its tests, and the prod-outage "
    "apology before the on-call human even finds their laptop."
)


def main() -> None:
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(LINE + "\n")


if __name__ == "__main__":
    main()
