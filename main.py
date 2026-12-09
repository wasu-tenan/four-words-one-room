#!/usr/bin/env python3
"""Four Words, One Room: The Line You Said Out Loud.

Writes one line of direct speech (at most 140 characters) to entry.txt:
a sentence actually said out loud in a room and immediately regretted,
with one sentence of context before it.

Stdlib only, no network, deterministic: every run writes the same bytes.
"""

import argparse
import os
import sys
from pathlib import Path

ENTRY = 'Her husband walked in mid-sentence. "The baby isn\'t yours."'


def resolve_output_path(cli_output: str | None) -> Path:
    if cli_output:
        return Path(cli_output)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if out_dir:
        return Path(out_dir) / "entry.txt"
    return Path("/output/entry.txt")


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        description="Write the Four Words, One Room entry to entry.txt."
    )
    parser.add_argument(
        "--output",
        default=None,
        help="Path of the entry file to write "
        "(default: $MAKEFUN_OUTPUT_DIR/entry.txt or /output/entry.txt).",
    )
    args = parser.parse_args(argv)

    path = resolve_output_path(args.output)
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(ENTRY, encoding="utf-8")
    return 0


if __name__ == "__main__":
    sys.exit(main())
