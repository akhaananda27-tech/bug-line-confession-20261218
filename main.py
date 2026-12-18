#!/usr/bin/env python3
"""Emit the bug-line confession entry for the make.fun judge.

Reads the entry text bundled beside this file and writes it to
$MAKEFUN_OUTPUT_DIR/entry.txt (falling back to ./output), then prints it.
"""

import os
from pathlib import Path


def main() -> None:
    here = Path(__file__).resolve().parent
    text = (here / "entry.txt").read_text(encoding="utf-8").strip()
    assert "\n" not in text and 1 <= len(text) <= 200, "entry must be one line, 1-200 chars"

    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(text + "\n", encoding="utf-8")

    print(text)


if __name__ == "__main__":
    main()
