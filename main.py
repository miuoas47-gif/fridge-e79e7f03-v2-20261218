#!/usr/bin/env python3
"""One Line: The Fridge at Midnight - entry generator.

Writes a single original one-liner to entry.txt in the directory named
by MAKEFUN_OUTPUT_DIR, falling back to /output.
"""

import os
from pathlib import Path

# Revised after testing v1 of this draft: the first line ("cold pizza
# is technically hydration") was a generic midnight-snack gag. This
# version is more specific and visual -- an exact time, cold spaghetti
# eaten with fingers over the sink, underwear -- and saves its twist
# for the final clause, where a one-liner earns its laugh.
LINE = (
    "At 12:14 a.m. I opened the fridge for water and ended up eating "
    "cold spaghetti with my fingers over the sink, in my underwear, "
    "like a raccoon who had somehow been approved for a mortgage."
)


def validate(line: str) -> str:
    """Enforce the competition shape: one line, 120-240 characters."""
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if not 120 <= len(line) <= 240:
        raise ValueError(f"entry length {len(line)} outside 120-240")
    return line


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    payload = (validate(LINE) + "\n").encode("utf-8")
    (output_dir / "entry.txt").write_bytes(payload)


if __name__ == "__main__":
    main()
