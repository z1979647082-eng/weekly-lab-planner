#!/usr/bin/env python
r"""Build a printable A4 Word lab booklet from Markdown.

This intentionally supports a small, predictable Markdown subset:
headings, paragraphs, ordered/unordered/check lists, pipe tables, and
the literal marker \pagebreak.
"""

from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path

try:
    from docx import Document
    from docx.enum.section import WD_SECTION
    from docx.enum.text import WD_BREAK
    from docx.shared import Cm, Pt
except ImportError as exc:  # pragma: no cover - user-facing dependency error
    raise SystemExit(
        "Missing dependency: python-docx. Install it with: pip install python-docx"
    ) from exc


HEADING_RE = re.compile(r"^(#{1,6})\s+(.*)$")
ORDERED_RE = re.compile(r"^\d+\.\s+(.*)$")
PLACEHOLDER_RE = re.compile(r"\{\{[^{}]+\}\}")


def clean_inline(text: str) -> str:
    text = text.strip()
    text = PLACEHOLDER_RE.sub("[待补充]", text)
    text = re.sub(r"`([^`]+)`", r"\1", text)
    text = re.sub(r"\*\*([^*]+)\*\*", r"\1", text)
    text = re.sub(r"\*([^*]+)\*", r"\1", text)
    return text


def normalize_markdown(markdown: str) -> tuple[str, int]:
    placeholders = PLACEHOLDER_RE.findall(markdown)
    if not placeholders:
        return markdown, 0
    return PLACEHOLDER_RE.sub("[待补充]", markdown), len(placeholders)


def is_table_line(line: str) -> bool:
    stripped = line.strip()
    return stripped.startswith("|") and stripped.endswith("|")


def is_separator_row(line: str) -> bool:
    cells = [cell.strip() for cell in line.strip().strip("|").split("|")]
    return bool(cells) and all(re.fullmatch(r":?-{3,}:?", cell or "") for cell in cells)


def split_table_row(line: str) -> list[str]:
    return [clean_inline(cell) for cell in line.strip().strip("|").split("|")]


def collect_table(lines: list[str], start: int) -> tuple[list[list[str]], int]:
    rows: list[list[str]] = []
    index = start
    while index < len(lines) and is_table_line(lines[index]):
        if not is_separator_row(lines[index]):
            rows.append(split_table_row(lines[index]))
        index += 1
    return rows, index


def add_table(document: Document, rows: list[list[str]]) -> None:
    if not rows:
        return
    width = max(len(row) for row in rows)
    table = document.add_table(rows=len(rows), cols=width)
    table.style = "Table Grid"
    for row_index, row in enumerate(rows):
        for col_index in range(width):
            cell_text = row[col_index] if col_index < len(row) else ""
            table.cell(row_index, col_index).text = cell_text
        if row_index == 0:
            for cell in table.rows[row_index].cells:
                for paragraph in cell.paragraphs:
                    for run in paragraph.runs:
                        run.bold = True
    document.add_paragraph()


def add_paragraph(document: Document, text: str, style: str | None = None) -> None:
    paragraph = document.add_paragraph(style=style)
    paragraph.add_run(clean_inline(text))


def configure_document(document: Document) -> None:
    section = document.sections[0]
    section.page_width = Cm(21)
    section.page_height = Cm(29.7)
    section.top_margin = Cm(1.8)
    section.bottom_margin = Cm(1.8)
    section.left_margin = Cm(1.8)
    section.right_margin = Cm(1.8)

    styles = document.styles
    styles["Normal"].font.name = "Microsoft YaHei"
    styles["Normal"].font.size = Pt(10.5)
    for style_name in ["Heading 1", "Heading 2", "Heading 3"]:
        styles[style_name].font.name = "Microsoft YaHei"


def markdown_to_docx(markdown: str, output_path: Path) -> None:
    document = Document()
    configure_document(document)

    lines = markdown.splitlines()
    index = 0
    while index < len(lines):
        line = lines[index].rstrip()
        stripped = line.strip()

        if not stripped:
            index += 1
            continue

        if stripped == r"\pagebreak":
            paragraph = document.add_paragraph()
            paragraph.add_run().add_break(WD_BREAK.PAGE)
            index += 1
            continue

        if is_table_line(line):
            rows, index = collect_table(lines, index)
            add_table(document, rows)
            continue

        heading = HEADING_RE.match(stripped)
        if heading:
            level = min(len(heading.group(1)), 3)
            text = clean_inline(heading.group(2))
            document.add_heading(text, level=level)
            index += 1
            continue

        if stripped.startswith("- [ ] "):
            add_paragraph(document, "☐ " + stripped[6:], style="List Bullet")
            index += 1
            continue

        if stripped.startswith("- [x] ") or stripped.startswith("- [X] "):
            add_paragraph(document, "☑ " + stripped[6:], style="List Bullet")
            index += 1
            continue

        if stripped.startswith("- "):
            add_paragraph(document, stripped[2:], style="List Bullet")
            index += 1
            continue

        ordered = ORDERED_RE.match(stripped)
        if ordered:
            add_paragraph(document, ordered.group(1), style="List Number")
            index += 1
            continue

        add_paragraph(document, stripped)
        index += 1

    output_path.parent.mkdir(parents=True, exist_ok=True)
    document.save(output_path)


def main() -> None:
    parser = argparse.ArgumentParser(description="Build a printable lab booklet .docx from Markdown.")
    parser.add_argument("input", type=Path, help="Input Markdown booklet path")
    parser.add_argument("output", type=Path, help="Output .docx path")
    args = parser.parse_args()

    if not args.input.exists():
        raise SystemExit(f"Input file not found: {args.input}")

    markdown = args.input.read_text(encoding="utf-8")
    markdown, placeholder_count = normalize_markdown(markdown)
    if placeholder_count:
        print(
            f"Warning: replaced {placeholder_count} unresolved template placeholder(s) with [待补充].",
            file=sys.stderr,
        )
    markdown_to_docx(markdown, args.output)
    print(f"Created {args.output}")


if __name__ == "__main__":
    main()
