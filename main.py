#!/usr/bin/env python3
"""Your Session Has Expired: The One-Line Version That Hurts.

Writes exactly one line — the 'your session has expired, please log in
again' notice, rewritten as funny and as painful as possible — to
/output/entry.txt (1-199 characters, UTF-8, single line).
"""

import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

LINE = (
    "The form took longer to fill than your permission lasted, so your "
    "answers expired somewhere between the last box and Submit \u2014 "
    "please re-enter everything, starting with yourself."
)


def main() -> None:
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
