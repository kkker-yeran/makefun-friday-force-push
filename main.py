#!/usr/bin/env python3
"""Write the single-line Friday force-push entry to a file."""

import argparse
import os
import stat
import sys
from pathlib import Path


ENTRY = "Sorry — I hallucinated a Friday merge approval in perfect formatting, and main believed me before anyone could fact-check either of us."


def validate_entry(entry: str) -> str:
    """Return the entry if it is a single non-empty line; otherwise raise."""
    if not isinstance(entry, str):
        raise ValueError("entry must be a string")
    if not entry.strip():
        raise ValueError("entry must not be empty")
    if entry != entry.strip():
        raise ValueError("entry must not have leading or trailing whitespace")
    if "\n" in entry or "\r" in entry:
        raise ValueError("entry must be a single line")
    return entry


def write_entry(output_path: Path, entry: str = ENTRY) -> Path:
    """Validate and write the entry as one line with mode 0644."""
    validated = validate_entry(entry)
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(validated + "\n", encoding="utf-8")
    os.chmod(output_path, stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH)
    return output_path


def parse_args(argv: list[str] | None = None) -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Write the Friday force-push entry to a file."
    )
    parser.add_argument(
        "output",
        nargs="?",
        help="output file path (default: /output/entry.txt)",
    )
    parser.add_argument(
        "-o",
        "--output",
        dest="output_option",
        help="output file path (default: /output/entry.txt; overrides the positional argument)",
    )
    args = parser.parse_args(argv)
    if args.output and args.output_option and args.output != args.output_option:
        parser.error("positional output and --output must match if both are given")
    args.output_path = Path(args.output_option or args.output or "/output/entry.txt")
    return args


def main(argv: list[str] | None = None) -> int:
    args = parse_args(argv)
    try:
        write_entry(args.output_path)
    except (OSError, ValueError) as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 1
    print(ENTRY)
    print(f"({len(ENTRY)} characters)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
