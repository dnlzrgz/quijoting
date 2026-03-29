#!/usr/bin/env -S uv run --script
#
# /// script
# requires-python=">=3.10"
# ///

import argparse
import json
from collections import defaultdict
from pathlib import Path


def parse_clippings(file_path: str, books: dict) -> None:
    content = file_path.read_text(encoding="utf-8-sig")
    blocks = content.split("==========")

    for block in blocks:
        lines = [line.strip() for line in block.strip().splitlines() if line.strip()]
        if len(lines) >= 3:
            title = lines[0].lstrip("\ufeff")
            quote = "\n".join(lines[2:])
            books[title].append(quote)


def main() -> None:
    parser = argparse.ArgumentParser(
        prog="quijoting",
        description="An extremely simple script to extract Kindle clippings.",
    )
    parser.add_argument(
        "clipping_files",
        nargs="+",
        type=Path,
        help="One or more Kindle clippings files.",
    )
    parser.add_argument(
        "--format",
        "-f",
        choices=["txt", "json"],
        default="txt",
        help="Output format (default: txt).",
    )

    args = parser.parse_args()

    all_books = defaultdict(list)
    for path in args.clipping_files:
        if path.exists():
            parse_clippings(path, all_books)
        else:
            print(f"Warning: file not found: {path}")

    if args.format == "json":
        print(json.dumps(all_books, indent=4, ensure_ascii=False))
    else:
        for title, quotes in all_books.items():
            print(f"\n{title}")
            print("-" * len(title))
            for quote in quotes:
                print(f"- {quote}")


if __name__ == "__main__":
    main()
