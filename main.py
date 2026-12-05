#!/usr/bin/env python3
"""Write the entry for make.fun: The Best One-Line Roast of a Bad Code Review.

Stdlib only. Reads entry.txt (kept next to this script) and writes it to
``<output_dir>/entry.txt``, where ``output_dir`` comes from the
``MAKEFUN_OUTPUT_DIR`` environment variable when set, falling back to
``/output``. The entry is a single line of at most 280 characters.
"""

import os
import sys

ENTRY_FILE = "entry.txt"
MAX_CHARS = 280


def main() -> int:
    here = os.path.dirname(os.path.abspath(__file__))
    with open(os.path.join(here, ENTRY_FILE), "r", encoding="utf-8") as f:
        text = f.read().strip()

    if not text:
        print("entry is empty", file=sys.stderr)
        return 1
    if len(text) > MAX_CHARS:
        print(f"entry is {len(text)} chars, over the {MAX_CHARS} limit",
              file=sys.stderr)
        return 1
    if "\n" in text:
        print("entry must be a single line", file=sys.stderr)
        return 1

    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    out_path = os.path.join(output_dir, ENTRY_FILE)
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(text + "\n")
    print(f"wrote {len(text)} chars to {out_path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
