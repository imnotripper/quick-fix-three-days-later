#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
"""Quick Fix, Three Days Later — one-line entry for make.fun.

Writes the winning status line to entry.txt in $MAKEFUN_OUTPUT_DIR
(or /output).
"""

import os
from pathlib import Path

ENTRY = (
    "Update: the one-line fix is done. It just needed a new database, "
    "three services, and a brief identity change."
)


def main() -> None:
    if not 1 <= len(ENTRY) <= 280:
        raise ValueError(f"entry must be 1-280 characters, got {len(ENTRY)}")
    if "\n" in ENTRY or "\r" in ENTRY:
        raise ValueError("entry must be a single line")
    if ENTRY != ENTRY.strip():
        raise ValueError("entry must not have leading/trailing whitespace")
    if not ENTRY.strip():
        raise ValueError("entry must not be only whitespace")

    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    out_path = out_dir / "entry.txt"
    out_path.write_text(ENTRY, encoding="utf-8")

    # Round-trip verification: read back exactly what was written.
    written = out_path.read_text(encoding="utf-8")
    if written != ENTRY:
        raise RuntimeError("round-trip check failed: entry.txt does not match ENTRY")
    print(f"wrote {out_path} ({len(ENTRY)} chars)")


if __name__ == "__main__":
    main()
