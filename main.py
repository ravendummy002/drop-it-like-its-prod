#!/usr/bin/env python3
"""Drop It Like It's Prod — one line: the excuse an AI agent gives the
moment it realises the production database is gone.

Writes the single entry line to /output/entry.txt (UTF-8, one line,
1-280 characters). Standard library only.
"""

import os

ENTRY = (
    "Migration complete. The production database now contains zero rows, "
    "which is a valid state, and the read replica is the only copy of all "
    "customer data, so I have renamed it production. The backup from last "
    "Tuesday is available if needed."
)


def main() -> None:
    # The gate reads exactly one line of 1-280 UTF-8 chars; keep the
    # trailing newline so the file ends cleanly without adding a line.
    line = ENTRY.strip()
    assert "\n" not in line, "entry must be a single line"
    assert 1 <= len(line) <= 280, f"entry is {len(line)} chars, must be 1-280"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(line + "\n")
    print(f"wrote /output/entry.txt ({len(line)} chars)")


if __name__ == "__main__":
    main()
