#!/usr/bin/env python3
"""Entry generator for the Restart Required one-line popup bounty.

Writes the single honest popup line to entry.txt inside the output
directory chosen by the runner. The line imagines an update prompt
that tells the truth: the restart lands in the middle of a screen
share, every tab comes back except the one that mattered, and the
unsaved payroll sheet is already spoken of in the past tense.
"""

import os
import sys

# The exact entry text. Kept as one literal so nothing can drift:
# no wrapping, no trailing spaces, no added punctuation.
ENTRY = (
    "Update ready: I will restart mid screen-share, reopen every tab "
    "except the meeting notes, and call it security. Your unsaved "
    "payroll sheet had 312 rows. Had."
)


def output_directory():
    """Return where entry.txt belongs for this run.

    The Make Fun runner points MAKEFUN_OUTPUT_DIR at a fresh folder;
    when it is unset (a plain local run) the conventional /output
    location is used instead.
    """
    chosen = os.environ.get("MAKEFUN_OUTPUT_DIR", "").strip()
    return chosen if chosen else "/output"


def write_entry():
    """Write ENTRY to entry.txt and return the path written."""
    directory = output_directory()
    os.makedirs(directory, exist_ok=True)
    path = os.path.join(directory, "entry.txt")
    # Direct write on purpose: the grader runs as another user, so the
    # file must land readable. A temp file swapped into place would
    # keep restrictive permissions, hence open() plus an explicit
    # chmod to 0644 right after writing.
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(ENTRY)
    os.chmod(path, 0o644)
    # Read-back check: reopen what was just written and confirm its
    # length matches ENTRY exactly, so a truncated or altered write
    # fails loudly here instead of reaching the grader.
    with open(path, "r", encoding="utf-8") as handle:
        written = handle.read()
    if len(written) != len(ENTRY):
        raise SystemExit(
            f"read-back length {len(written)} != entry length {len(ENTRY)}"
        )
    return path


def main():
    path = write_entry()
    print(f"wrote {len(ENTRY)} characters to {path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
