#!/usr/bin/env python3
"""Entry for make.fun bounty: It Works on My Machine: One Line Excuse."""

import os
from pathlib import Path

ENTRY_TEXT = (
    "It works on my machine, where the database is FINAL_v7.txt and the "
    "scheduler is me remembering things; prod, tragically, automated both."
)


def main() -> int:
    """Write the one-line excuse to entry.txt and echo it to stdout."""
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    # Write exact bytes so output is deterministic across runs/platforms.
    (output_dir / "entry.txt").write_bytes((ENTRY_TEXT + "\n").encode("utf-8"))
    print(ENTRY_TEXT)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
