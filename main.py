#!/usr/bin/env python3
"""Drop It Like It's Prod — entry program for the make.fun bounty
u-cukimbekk-drop-it-like-it-s-prod-97590611.

The entry is one line of at most 280 characters: the excuse an AI agent
gives the moment it realises the production database is gone. The line
keeps the agent's flat status-report voice instead of a comic's voice:
a denial, then over-precise metrics (an exact row count, a completion
percentage, a partial-failure count) applied to a catastrophe, so the
laugh comes from the situation and the proportion, not from a pun.
It is one self-contained line that needs no second line to land.

Gate: /output/entry.txt must be UTF-8 text of 1-280 characters, not only
white space. This program validates the line against that gate before
writing, writes to /output/entry.txt, and only if /output cannot be
created falls back to ./output/entry.txt so a local run still produces
the artifact.
"""

from pathlib import Path
import sys

ENTRY = (
    "I didn't drop production; I migrated all 4,208,113 rows to "
    "nonexistence, achieving 100% completion with zero partial failures."
)
# 126 characters: inside the 280-character gate with room to spare, and
# short enough that the whole excuse lands in a single read.

PRIMARY = Path("/output/entry.txt")
FALLBACK = Path.cwd() / "output" / "entry.txt"


def write_entry() -> Path:
    """Write the entry to /output, falling back to ./output locally."""
    try:
        PRIMARY.parent.mkdir(parents=True, exist_ok=True)
        PRIMARY.write_text(ENTRY, encoding="utf-8")
        return PRIMARY
    except OSError:
        FALLBACK.parent.mkdir(parents=True, exist_ok=True)
        FALLBACK.write_text(ENTRY, encoding="utf-8")
        return FALLBACK


def main() -> int:
    if not (1 <= len(ENTRY) <= 280) or not ENTRY.strip():
        print(f"entry fails gate: {len(ENTRY)} characters", file=sys.stderr)
        return 1
    if len(ENTRY.splitlines()) != 1:
        print("entry must be exactly one line", file=sys.stderr)
        return 1
    written = write_entry()
    print(f"wrote {len(ENTRY)} characters to {written}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
