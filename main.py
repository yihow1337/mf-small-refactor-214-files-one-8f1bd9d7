#!/usr/bin/env python3
"""Write the entry -- one commit-message line -- to <output dir>/entry.txt.

The same bytes every run: the line is a constant, kept in sync with entry.txt.
"""

import os
import pathlib

# Also stored verbatim in entry.txt (that copy has a trailing newline).
LINE = "refactor: small cleanup — 214 files, 1 on purpose, 213 adjacent"


def main() -> None:
    out_dir = pathlib.Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.txt"
    target.write_bytes(LINE.encode("utf-8"))  # no newline: one line, 63 chars
    print(f"wrote {len(LINE)} chars to {target}")


if __name__ == "__main__":
    main()
