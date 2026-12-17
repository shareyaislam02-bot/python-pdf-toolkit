"""
Python PDF Toolkit
==================
Merge, split, extract text, rotate pages, and inspect PDF metadata.

Author : Shareya Islam (DEVELOPER)
GitHub : shareyaislam02-bot (https://github.com/shareyaislam02-bot)
Email  : shareyaislam02@gmail.com

Install:
    pip install pypdf

Usage:
    python pdf_toolkit.py merge out.pdf a.pdf b.pdf c.pdf
    python pdf_toolkit.py split input.pdf ./pages
    python pdf_toolkit.py extract input.pdf output.txt
    python pdf_toolkit.py pages input.pdf 1-3,5 selected.pdf
    python pdf_toolkit.py rotate input.pdf rotated.pdf --angle 90
    python pdf_toolkit.py info input.pdf
"""

from __future__ import annotations

import argparse
import sys
from pathlib import Path

try:
    from pypdf import PdfReader, PdfWriter
except ImportError:
    sys.exit("Missing dependency: run  pip install pypdf")


def parse_pages(spec: str, total: int) -> list[int]:
    """Parse '1-3,5' into zero-based page indexes."""
    indexes: list[int] = []
    for part in spec.split(","):
        part = part.strip()
        if "-" in part:
            start, end = part.split("-", 1)
            indexes.extend(range(int(start) - 1, int(end)))
        elif part:
            indexes.append(int(part) - 1)
    return [i for i in indexes if 0 <= i < total]


def save(writer: PdfWriter, output: Path) -> None:
    with output.open("wb") as handle:
        writer.write(handle)
    print(f"Saved -> {output}")


def cmd_merge(output: Path, inputs: list[Path]) -> int:
    writer = PdfWriter()
    for source in inputs:
        for page in PdfReader(str(source)).pages:
            writer.add_page(page)
    save(writer, output)
    return 0


def cmd_split(source: Path, out_dir: Path) -> int:
    reader = PdfReader(str(source))
    out_dir.mkdir(parents=True, exist_ok=True)
    for number, page in enumerate(reader.pages, start=1):
        writer = PdfWriter()
        writer.add_page(page)
        save(writer, out_dir / f"{source.stem}_page_{number:03d}.pdf")
    print(f"Split into {len(reader.pages)} file(s) in {out_dir}")
    return 0


def cmd_extract(source: Path, output: Path) -> int:
    reader = PdfReader(str(source))
    chunks = []
    for number, page in enumerate(reader.pages, start=1):
        chunks.append(f"\n--- Page {number} ---\n")
        chunks.append(page.extract_text() or "")
    output.write_text("\n".join(chunks), encoding="utf-8")
    print(f"Extracted text from {len(reader.pages)} page(s) -> {output}")
    return 0


def cmd_pages(source: Path, spec: str, output: Path) -> int:
    reader = PdfReader(str(source))
    writer = PdfWriter()
    for index in parse_pages(spec, len(reader.pages)):
        writer.add_page(reader.pages[index])
    save(writer, output)
    return 0


def cmd_rotate(source: Path, output: Path, angle: int) -> int:
    reader = PdfReader(str(source))
    writer = PdfWriter()
    for page in reader.pages:
        writer.add_page(page.rotate(angle))
    save(writer, output)
    return 0


def cmd_info(source: Path) -> int:
    reader = PdfReader(str(source))
    print(f"File  : {source}")
    print(f"Pages : {len(reader.pages)}")
    metadata = reader.metadata
    if metadata:
        for key in ("title", "author", "subject", "creator", "producer"):
            value = getattr(metadata, key, None)
            if value:
                print(f"{key.capitalize():<7}: {value}")
    return 0


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Merge, split, extract and inspect PDFs.")
    sub = parser.add_subparsers(dest="command", required=True)
    p = sub.add_parser("merge", help="Merge PDFs into one")
    p.add_argument("output", type=Path); p.add_argument("inputs", nargs="+", type=Path)
    p = sub.add_parser("split", help="Split a PDF into one file per page")
    p.add_argument("source", type=Path); p.add_argument("out_dir", type=Path)
    p = sub.add_parser("extract", help="Extract text to a .txt file")
    p.add_argument("source", type=Path); p.add_argument("output", type=Path)
    p = sub.add_parser("pages", help="Extract selected pages, e.g. 1-3,5")
    p.add_argument("source", type=Path); p.add_argument("spec"); p.add_argument("output", type=Path)
    p = sub.add_parser("rotate", help="Rotate all pages")
    p.add_argument("source", type=Path); p.add_argument("output", type=Path)
    p.add_argument("--angle", type=int, default=90, choices=[90, 180, 270])
    p = sub.add_parser("info", help="Show page count and metadata")
    p.add_argument("source", type=Path)
    args = parser.parse_args(argv)
    if args.command == "merge": return cmd_merge(args.output, args.inputs)
    if args.command == "split": return cmd_split(args.source, args.out_dir)
    if args.command == "extract": return cmd_extract(args.source, args.output)
    if args.command == "pages": return cmd_pages(args.source, args.spec, args.output)
    if args.command == "rotate": return cmd_rotate(args.source, args.output, args.angle)
    if args.command == "info": return cmd_info(args.source)
    return 2


if __name__ == "__main__":
    sys.exit(main())
