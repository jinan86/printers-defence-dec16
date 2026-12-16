#!/usr/bin/env python3
"""Write the office printer's one-line defence.

The line gives the printer a motive nobody else in the field is
using: it is never invited to meetings, so a whole office suddenly
gathered round it five minutes before the deadline reads, to the
printer, as its performance review. It panics and jams. That keeps
the excuse in the first person, lands the twist on the first read,
and ends on the jam itself.
"""

import os

ENTRY = (
    "Nobody invites me to meetings, so when everyone gathered round "
    "five minutes before the deadline, I thought it was my performance "
    "review, panicked, and jammed."
)


def validate(entry: str) -> None:
    """Enforce the gate: one UTF-8 line of 1-200 non-blank characters."""
    if "\n" in entry or "\r" in entry:
        raise ValueError("entry must be a single line")
    if not 1 <= len(entry) <= 200:
        raise ValueError(f"entry must be 1-200 characters, got {len(entry)}")
    if not entry.strip():
        raise ValueError("entry must not be only whitespace")
    if entry != entry.strip():
        raise ValueError("entry must not carry leading or trailing space")
    entry.encode("utf-8")  # raises if not encodable as UTF-8


def main() -> None:
    validate(ENTRY)
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
