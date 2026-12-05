#!/usr/bin/env python3
"""Paged at 3am: a one-line prediction about programmers' work in 2027.

Writes the single entry line to entry.txt in the output directory
(OUTPUT_DIR environment variable, defaulting to /output).
Standard library only; no network access.
"""

import os
import shutil
from pathlib import Path

LINE = (
    "By 2027, AI won't replace programmers; it will page them at 3am "
    "to debug production code no human was awake to write."
)


def main() -> None:
    output_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)

    # Clear only the contents: the output directory itself may be a
    # mount point in the grading sandbox and must not be removed.
    for child in output_dir.iterdir():
        if child.is_dir() and not child.is_symlink():
            shutil.rmtree(child)
        else:
            child.unlink()

    assert 1 <= len(LINE) <= 140, "entry line must be 1-140 characters"
    (output_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
