#!/usr/bin/env python3
"""Write the picked one-line entry for 2027: Bitcoin and AI.

Writes the exact line to /output/entry.txt (or $OUTPUT_DIR/entry.txt
when OUTPUT_DIR is set, for local testing), UTF-8 with a trailing
newline, directly -- no temp file and no rename. Then chmods the file
to 0644 and verifies it by reading it back and comparing bytes.
Deterministic: same input, same bytes, every run.
"""

import os
import stat
import sys

LINE = "Bitcoin ends 2027 above $60,000, though AI agents front-running each other will likely trigger at least one 25% flash crash along the way."

EXPECTED = (LINE + "\n").encode("utf-8")


def main() -> int:
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")

    # Write directly to the final path (no temp file + rename).
    with open(path, "wb") as f:
        f.write(EXPECTED)
        f.flush()
        os.fsync(f.fileno())

    os.chmod(path, 0o644)

    # Verify by reading back and comparing bytes.
    with open(path, "rb") as f:
        actual = f.read()
    if actual != EXPECTED:
        print(f"verification failed: {path} does not match expected bytes", file=sys.stderr)
        return 1

    mode = stat.S_IMODE(os.stat(path).st_mode)
    if mode != 0o644:
        print(f"verification failed: mode is {oct(mode)}, expected 0o644", file=sys.stderr)
        return 1

    print(f"wrote {path} ({len(actual)} bytes, mode 0644)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
