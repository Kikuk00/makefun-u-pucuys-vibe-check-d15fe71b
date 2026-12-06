#!/usr/bin/env python3
"""Vibe Check — one funny, specific sentence naming the vibe this
make.fun bounty-pipeline codebase gives off.

Writes the line to entry.txt under MAKEFUN_OUTPUT_DIR first, then
/output, then ./output.
"""

import os
from pathlib import Path

LINE = (
    "A filing cabinet of repos all named makefun-<slug>, where the only "
    "file anyone trusts is a markdown log no one dares to delete \u2014 "
    "and the README badges outnumber the tests."
)


def pick_output_dir() -> Path:
    for candidate in (os.environ.get("MAKEFUN_OUTPUT_DIR"), "/output"):
        if candidate:
            return Path(candidate)
    return Path.cwd() / "output"


def main() -> None:
    target = pick_output_dir() / "entry.txt"
    target.parent.mkdir(parents=True, exist_ok=True)
    line = LINE.strip()
    if not 1 <= len(line) <= 199:
        raise ValueError(f"line is {len(line)} characters, must be 1-199")
    target.write_text(line + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
