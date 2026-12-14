#!/usr/bin/env python3
"""Write a one-line Friday force-push excuse to /output/entry.txt."""

import argparse
import os
import sys

ENTRY = "Sorry — I hallucinated a Friday merge approval in perfect formatting, and main believed me before anyone could fact-check either of us."
DEFAULT_OUTPUT_PATH = "/output/entry.txt"


MAX_ENTRY_LENGTH = 500


def validate_entry(text: str) -> str:
    if not text or not text.strip():
        raise ValueError("entry must not be empty")
    if text != text.strip():
        raise ValueError("entry must not have leading or trailing whitespace")
    if len(text) > MAX_ENTRY_LENGTH:
        raise ValueError(f"entry must be at most {MAX_ENTRY_LENGTH} characters")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    return text


def write_entry(path: str, text: str) -> None:
    parent = os.path.dirname(os.path.abspath(path))
    os.makedirs(parent, exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)
    os.chmod(path, 0o644)


def main(argv=None):
    parser = argparse.ArgumentParser(
        description="Write a one-line Friday force-push excuse."
    )
    parser.add_argument("--output", default=DEFAULT_OUTPUT_PATH)
    args = parser.parse_args(argv)
    try:
        text = validate_entry(ENTRY)
        write_entry(args.output, text)
    except Exception as exc:
        print(f"error: failed to write entry to {args.output}: {exc}", file=sys.stderr)
        return 1
    print(
        f"wrote {len(text)} characters "
        f"({len(text.encode('utf-8'))} bytes) to {args.output}"
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
