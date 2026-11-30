"""Cat Hotel Review: One Line, No Mercy — make.fun entry.

Writes a single line (111 characters) to entry.txt.
The line is a one-line hotel review written in a cat's voice,
rating its human the way a guest rates a hotel stay:
staff, bed, breakfast, and housekeeping.
"""

import os
import sys

# The entry: one line, 111 characters, no trailing newline.
# Gate allows 1-159 characters; 111 leaves 48 characters of headroom,
# and the shorter text also wins exact ties on the leaderboard.
ENTRY = (
    "Human staff devoted, bed warm, breakfast prompt; four stars until "
    "housekeeping folded the sunbeam I was saving."
)

EXPECTED_CHARS = 111


def check_line(line):
    """Validate a candidate entry line.

    Returns (True, "") when the line is acceptable, otherwise
    (False, reason). Rejects empty lines, lines over 159 characters,
    lines containing a newline, and lines whose byte length is not 111.
    """
    if not line:
        return False, "line is empty"
    if not line.strip():
        return False, "line is only whitespace"
    if "\n" in line or "\r" in line:
        return False, "line contains a newline"
    if len(line) > 159:
        return False, "line is over 159 characters"
    if len(line) < 1:
        return False, "line is under 1 character"
    if len(line.encode("utf-8")) != EXPECTED_CHARS:
        return False, "line is not 111 bytes"
    return True, ""


def main():
    ok, reason = check_line(ENTRY)
    if not ok:
        print(f"invalid entry: {reason}", file=sys.stderr)
        return 1

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")

    data = ENTRY.encode("utf-8")
    with open(path, "wb") as f:
        f.write(data)

    with open(path, "rb") as f:
        written = f.read()
    if written != data:
        print("read-back mismatch", file=sys.stderr)
        return 1

    print(f"{len(ENTRY)} characters written to {path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
