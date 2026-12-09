#!/usr/bin/env python3
"""Write the Friday 5 PM hotfix commit line to /output/entry.txt.

Stdlib only, no network, no input files: the line is a constant chosen
for sharpness, so the program is fully deterministic.
"""

from pathlib import Path

ENTRY = "hotfix: Friday 5pm deploy broke checkout; reverted"


def main() -> None:
    # Gate: the entry must be 1-100 characters, not only whitespace.
    assert 1 <= len(ENTRY) <= 100 and ENTRY.strip(), "entry fails the gate"
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
