#!/usr/bin/env python3
"""Entry generator: Restart Required to Update - The Honest One-Line Popup."""

import os
import sys

SEGMENTS = [
    "Update ready: I will restart mid screen-share, ",
    "reopen every tab except the meeting notes, ",
    "and call it security. ",
    "Your unsaved payroll sheet had 312 rows. ",
    "Had.",
]

ENTRY = "".join(SEGMENTS)


def main():
    if len(ENTRY) != 157:
        raise SystemExit(f"entry length {len(ENTRY)} != 157")
    if "\n" in ENTRY or ENTRY != ENTRY.strip():
        raise SystemExit("entry must be a single line without edge spaces")

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(ENTRY + "\n")
    os.chmod(path, 0o644)
    # Read-back check: the file on disk must match the entry exactly.
    with open(path, "r", encoding="utf-8") as fh:
        written = fh.read()
    if written != ENTRY + "\n":
        raise SystemExit("read-back mismatch: entry.txt differs from ENTRY")
    print(f"wrote {path} ({len(ENTRY)} chars)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
