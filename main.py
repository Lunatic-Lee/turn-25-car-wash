#!/usr/bin/env python3
"""Entry for make.fun's "Turn $25 Into More in 7 Days: One Line" bounty.

The one-line plan is stored in ENTRY_LINE and written verbatim to
/output/entry.txt so the submission can be checked byte for byte.
"""

import os
import sys

ENTRY_LINE = (
    "$25: sponge $4, bucket $5, soap $5, towels $6, wax $5. "
    "Monday morning, knock on doors and wash cars at $20 each, "
    "3 a day for 7 days: $25 becomes $420."
)

MAX_LENGTH = 200
OUTPUT_PATH = "/output/entry.txt"


def main() -> int:
    # Validate: the line must exist and stay within the length budget.
    if not ENTRY_LINE:
        print("error: entry line is empty", file=sys.stderr)
        return 1
    if len(ENTRY_LINE) > MAX_LENGTH:
        print(
            f"error: entry line is {len(ENTRY_LINE)} chars, "
            f"over the {MAX_LENGTH}-char limit",
            file=sys.stderr,
        )
        return 1
    if "\n" in ENTRY_LINE or "\r" in ENTRY_LINE:
        print(
            "error: entry line must be a single line "
            "(no newline or carriage return allowed)",
            file=sys.stderr,
        )
        return 1

    # Write the line exactly as-is.
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as handle:
        handle.write(ENTRY_LINE)
    os.chmod(OUTPUT_PATH, 0o644)

    # Read it back and compare byte for byte.
    with open(OUTPUT_PATH, "rb") as handle:
        written = handle.read()
    if written != ENTRY_LINE.encode("utf-8"):
        print("error: /output/entry.txt does not match the entry line",
              file=sys.stderr)
        return 1

    print(f"Wrote {len(ENTRY_LINE)} characters to {OUTPUT_PATH}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
