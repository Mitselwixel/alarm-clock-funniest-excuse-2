#!/usr/bin/env python3
"""The Alarm Clock's Funniest Excuse — replacement entry.

Writes one line, the excuse the alarm clock gives for letting its owner
sleep in, to $MAKEFUN_OUTPUT_DIR/entry.txt (default /output/entry.txt).

Python 3 standard library only. Deterministic: the same line every run.
Self-checks on every run and exits non-zero on any failure:
  - 1-100 characters
  - a single line (no newline characters inside the text)
  - no control characters (tabs, NUL, DEL, etc.)
  - not only whitespace
  - no trailing whitespace
  - byte-identical read-back round trip

Only the output FILE is chmod 0o644 after writing it. The output
directory itself is never chmodded (the grader runs as uid 65534 and
chmod on /output fails with EPERM).
"""

import os
import sys

LINE = "I took your sleep-mumbled 'five more minutes' as a direct order from management."


def fail(message):
    print(f"error: {message}", file=sys.stderr)
    sys.exit(1)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    out_path = os.path.join(out_dir, "entry.txt")

    # Gate checks on the line itself, before writing anything.
    if not (1 <= len(LINE) <= 100):
        fail(f"line is {len(LINE)} characters, must be 1-100")
    if "\n" in LINE or "\r" in LINE:
        fail("line must be a single line")
    if any(ord(c) < 0x20 or ord(c) == 0x7F for c in LINE):
        fail("line must not contain control characters")
    if not LINE.strip():
        fail("line must not be only whitespace")
    if LINE != LINE.rstrip():
        fail("line must not have trailing whitespace")

    # Create the output directory if missing (mode 0755 for any
    # directories we create); never chmod an existing directory.
    os.makedirs(out_dir, mode=0o755, exist_ok=True)
    with open(out_path, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)
    # chmod the file only -- never the output directory.
    os.chmod(out_path, 0o644)

    # Read-back round trip: byte-identical to what we wrote.
    with open(out_path, "rb") as f:
        data = f.read()
    if data != LINE.encode("utf-8"):
        fail("read-back round trip mismatch")
    if len(data.decode("utf-8")) != len(LINE):
        fail("read-back character count mismatch")

    print(f"wrote {out_path} ({len(LINE)} characters)")


if __name__ == "__main__":
    main()
