#!/usr/bin/env python3
"""Write the one-line late-for-work excuse for this make.fun bounty.

The excuse is sayable at the office door: no traffic, no alarm clock,
no flat tyre -- just the universal humiliation of hunting for keys
that were in your hand the whole time, plus the honest minute it takes
to forgive yourself before facing your manager. At 116 characters it
sits inside the sealed 120-character cap with room to breathe.
"""

import os
from pathlib import Path

ENTRY = (
    "Sorry I'm late — I spent ten minutes looking for my keys "
    "while holding them, then needed a minute to forgive myself."
)

MAX_CHARS = 120


def validate(entry: str) -> None:
    if not entry:
        raise ValueError("entry must not be empty")
    if entry != entry.strip():
        raise ValueError("entry must not have surrounding whitespace")
    if len(entry) > MAX_CHARS:
        raise ValueError("entry exceeds the 120-character limit")
    if "\n" in entry or "\r" in entry or "\t" in entry:
        raise ValueError("entry must be a single line without tabs")
    if "  " in entry:
        raise ValueError("entry must not contain double spaces")
    if any(ord(char) < 32 or ord(char) == 127 for char in entry):
        raise ValueError("entry must not contain control characters")
    lowered = entry.lower()
    for cliche in ("traffic", "alarm", "flat tyre", "flat tire"):
        if cliche in lowered:
            raise ValueError(f"entry must avoid the usual {cliche!r} material")


def output_path() -> Path:
    configured = os.environ.get("MAKEFUN_OUTPUT")
    if configured:
        return Path(configured)
    if Path("/output").is_dir():
        return Path("/output/entry.txt")
    return Path("./output/entry.txt")


def main() -> int:
    validate(ENTRY)
    path = output_path()
    path.parent.mkdir(parents=True, exist_ok=True)
    expected = (ENTRY + "\n").encode("utf-8")
    path.write_bytes(expected)
    actual = path.read_bytes()
    assert actual == expected, "read-back verification failed: output mismatch"
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
