#!/usr/bin/env python3
"""Write the Bitcoin price forecast entry to /output/entry.txt."""
import os
import sys
from pathlib import Path


def main() -> int:
    source = Path(__file__).parent / "entry.txt"
    if not source.is_file():
        print(f"error: entry source missing: {source}", file=sys.stderr)
        return 1
    try:
        text = source.read_bytes().decode("utf-8")
    except UnicodeDecodeError as exc:
        print(f"error: entry is not valid UTF-8: {exc}", file=sys.stderr)
        return 1
    text = text.rstrip("\n")
    if not (1 <= len(text) <= 280) or not text.strip():
        print(f"error: entry must be 1-280 chars and not only whitespace (got {len(text)})", file=sys.stderr)
        return 1
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(text + "\n", encoding="utf-8")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
