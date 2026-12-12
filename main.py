#!/usr/bin/env python3
"""Session Expired — the one-line version that hurts.

Writes a single line (at most 199 characters) rewriting the
"your session has expired, please log in again" notice to
entry.txt in the output directory.
"""

import os
import sys

# The grader runs this file as `python3 -P -s main.py` from another
# directory, so the script's own directory is not on sys.path. Put it
# there explicitly so the entry stays self-contained wherever it runs.
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

ENTRY = (
    "The form took longer to fill than your permission lasted, so your "
    "answers expired somewhere between the last box and Submit — please "
    "re-enter everything, starting with yourself."
)

MIN_LENGTH = 1
MAX_LENGTH = 199


def check_gate(line):
    """Refuse to emit anything the sealed scorer would reject.

    The gate wants UTF-8 text of 1 to 199 characters, not only white
    space, on exactly one line. Failing loudly here beats writing an
    entry that scores a silent 0.
    """
    if not MIN_LENGTH <= len(line) <= MAX_LENGTH:
        raise ValueError(
            "entry is %d characters; the gate allows %d to %d"
            % (len(line), MIN_LENGTH, MAX_LENGTH)
        )
    if not line.strip():
        raise ValueError("entry is only white space")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    line.encode("utf-8")  # raises if the text is not encodable
    return line


def output_path():
    directory = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    return os.path.join(directory, "entry.txt")


def main():
    line = check_gate(ENTRY)
    path = output_path()
    # The output directory may not exist yet on a fresh grader run.
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(line + "\n")


if __name__ == "__main__":
    main()
