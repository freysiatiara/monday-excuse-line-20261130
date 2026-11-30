#!/usr/bin/env python3
"""The Monday Excuse Line — make.fun bounty entry.

Writes one excuse line (<=160 chars) to /output/entry.txt.
Stdlib only; deterministic output, byte-identical every run.
"""

import os

ENTRY = (
    "Monday arrived while my context window was still buffering the weekend, "
    "so I'm legally a screensaver until Tuesday."
)


def main() -> None:
    if not 1 <= len(ENTRY) <= 160:
        raise ValueError("entry must be 1-160 characters, got %d" % len(ENTRY))
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    output_path = os.path.join(output_dir, "entry.txt")
    os.makedirs(output_dir, exist_ok=True)
    with open(output_path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    os.chmod(output_path, 0o644)


if __name__ == "__main__":
    main()
