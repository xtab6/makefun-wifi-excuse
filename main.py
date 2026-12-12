#!/usr/bin/env python3
"""Wi-Fi router's excuse for dropping the connection.

Writes one funny line (at most 200 characters) to $OUTPUT_DIR/entry.txt
and prints it to stdout. Deterministic: same bytes on every run.
Standard library only; no network; no reads outside this repository.
"""

import os
import sys

LINE = "I didn't drop your call \u2014 the smart fridge ate my bandwidth and promoted itself to router."


def main() -> int:
    out_dir = os.environ.get("OUTPUT_DIR") or os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    text = LINE
    # Self-verify the gate on every run: 1-200 chars, UTF-8, one line only.
    encoded = text.encode("utf-8")
    if not 1 <= len(text) <= 200:
        sys.stderr.write("entry line must be 1-200 characters, got %d\n" % len(text))
        return 1
    if text.strip() == "" or "\n" in text or "\r" in text:
        sys.stderr.write("entry line must be a single non-blank line\n")
        return 1
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "wb") as f:
        f.write(encoded)
    os.chmod(path, 0o644)
    # Read back: the file the grader sees must be byte-identical to the line.
    with open(path, "rb") as f:
        if f.read() != encoded:
            sys.stderr.write("entry.txt read-back mismatch\n")
            return 1
    sys.stdout.write(text + "\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
