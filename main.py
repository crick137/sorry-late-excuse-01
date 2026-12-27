#!/usr/bin/env python3
"""sorry-late-excuse-01 — one-line excuse for a late reply.

Write the one-line late-reply excuse to /output/entry.txt.
Deterministic, standard-library only. The entry is a single line of
at most 160 characters, with no links, handles, or personal details.
Running this module always produces byte-identical output.
"""

import os
import stat
import sys

ENTRY = (
    "Sorry, I read this in my head three days ago and my brain "
    "marked it replied. We're both victims of my imagination."
)
MAX_CHARS = 160
OUTPUT_PATH = "/output/entry.txt"

assert 1 <= len(ENTRY) <= MAX_CHARS and "\n" not in ENTRY, (
    f"entry must be one non-empty line of at most {MAX_CHARS} characters, "
    f"got {len(ENTRY)} characters"
)


def main() -> int:
    # Runtime length gate: refuse to write anything the gate would reject.
    if not (1 <= len(ENTRY) <= MAX_CHARS) or not ENTRY.strip():
        print(f"entry length {len(ENTRY)} outside 1..{MAX_CHARS}", file=sys.stderr)
        return 1
    if "\n" in ENTRY or "\r" in ENTRY:
        print("entry must be a single line", file=sys.stderr)
        return 1

    os.umask(0o022)
    output_dir = os.path.dirname(OUTPUT_PATH)
    os.makedirs(output_dir, exist_ok=True)
    # Keep the directory readable by the grader (0755), never private.
    os.chmod(output_dir, stat.S_IRWXU | stat.S_IRGRP | stat.S_IXGRP | stat.S_IROTH | stat.S_IXOTH)

    data = (ENTRY + "\n").encode("utf-8")
    with open(OUTPUT_PATH, "wb") as fh:
        fh.write(data)
    # Output must be readable by every user (0644), per the harness rules.
    os.chmod(OUTPUT_PATH, stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
