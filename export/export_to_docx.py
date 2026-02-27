#!/usr/bin/env python3
"""
Export Markdown policies to Word (.docx) format.

Usage:
    python export/export_to_docx.py --input policies/security/access_control_policy.md
    python export/export_to_docx.py --all

Dependencies:
    pip install python-docx markdown beautifulsoup4
"""

import os
import sys
import argparse
import glob
from pathlib import Path

try:
    from docx import Document
    from docx.shared import Pt, RGBColor, Inches
    from docx.enum.text import WD_ALIGN_PARAGRAPH
except ImportError:
    print("[ERROR] python-docx not found. Run: pip install python-docx")
    sys.exit(1)

try:
    import markdown
    from bs4 import BeautifulSoup, NavigableString
except ImportError:
    print("[ERROR] markdown and beautifulsoup4 required. Run: pip install markdown beautifulsoup4")
    sys.exit(1)


ROOT_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUTPUT_DIR = os.path.join(ROOT_DIR, "export", "output")


# ---------------------------------------------------------------------------
# Document styling
# ---------------------------------------------------------------------------

def apply_heading_style(doc: Document, text: str, level: int):
    """Add a styled heading to the document."""
    heading = doc.add_heading(text, level=level)
    run = heading.runs[0] if heading.runs else heading.add_run(text)
    if level == 1:
        run.font.color.rgb = RGBColor(0x1F, 0x49, 0x7D)  # Dark blue
        run.font.size = Pt(18)
    elif level == 2:
        run.font.color.rgb = RGBColor(0x2E, 0x75, 0xB6)  # Medium blue
        run.font.size = Pt(14)
    elif level == 3:
        run.font.color.rgb = RGBColor(0x44, 0x72, 0xC4)  # Light blue
        run.font.size = Pt(12)
    return heading


def add_table_from_soup(doc: Document, table_tag):
    """Convert an HTML table element to a Word table."""
    rows = table_tag.find_all("tr")
    if not rows:
        return

    col_count = max(len(r.find_all(["td", "th"])) for r in rows)
    table = doc.add_table(rows=len(rows), cols=col_count)
    table.style = "Light Shading Accent 1"

    for i, row in enumerate(rows):
        cells = row.find_all(["td", "th"])
        for j, cell in enumerate(cells):
            if j < col_count:
                table.rows[i].cells[j].text = cell.get_text(strip=True)
                if cell.name == "th":
                    for run in table.rows[i].cells[j].paragraphs[0].runs:
                        run.bold = True

    doc.add_paragraph()


def process_html_to_docx(doc: Document, html_content: str):
    """Parse HTML and add content to the Word document."""
    soup = BeautifulSoup(html_content, "html.parser")

    for element in soup.children:
        if isinstance(element, NavigableString):
            continue

        tag = element.name

        if tag in ("h1", "h2", "h3", "h4", "h5", "h6"):
            level = int(tag[1])
            apply_heading_style(doc, element.get_text(strip=True), level)

        elif tag == "p":
            para = doc.add_paragraph(element.get_text(strip=True))
            para.paragraph_format.space_after = Pt(6)

        elif tag in ("ul", "ol"):
            for li in element.find_all("li", recursive=False):
                doc.add_paragraph(li.get_text(strip=True), style="List Bullet")

        elif tag == "table":
            add_table_from_soup(doc, element)

        elif tag in ("pre", "code"):
            para = doc.add_paragraph(element.get_text())
            para.style = "No Spacing"
            for run in para.runs:
                run.font.name = "Courier New"
                run.font.size = Pt(9)

        elif tag in ("blockquote",):
            para = doc.add_paragraph(element.get_text(strip=True))
            para.paragraph_format.left_indent = Inches(0.5)


def markdown_to_docx(md_filepath: str) -> str:
    """Convert a Markdown file to a Word document."""
    os.makedirs(OUTPUT_DIR, exist_ok=True)

    with open(md_filepath, "r", encoding="utf-8") as f:
        md_content = f.read()

    # Convert Markdown → HTML
    html = markdown.markdown(
        md_content,
        extensions=["tables", "fenced_code", "toc", "nl2br"],
    )

    # Build Word document
    doc = Document()

    # Document margins
    for section in doc.sections:
        section.top_margin = Inches(1)
        section.bottom_margin = Inches(1)
        section.left_margin = Inches(1.2)
        section.right_margin = Inches(1.2)

    # Add footer with filename
    footer = doc.sections[0].footer
    footer_para = footer.paragraphs[0]
    footer_para.text = f"Source: {os.path.basename(md_filepath)} | Generated: {Path(md_filepath).stem}"
    footer_para.alignment = WD_ALIGN_PARAGRAPH.CENTER

    process_html_to_docx(doc, html)

    stem = Path(md_filepath).stem
    out_path = os.path.join(OUTPUT_DIR, f"{stem}.docx")
    doc.save(out_path)
    return out_path


# ---------------------------------------------------------------------------
# CLI
# ---------------------------------------------------------------------------

def parse_args():
    parser = argparse.ArgumentParser(description="Export Markdown policies to Word (.docx)")
    group = parser.add_mutually_exclusive_group(required=True)
    group.add_argument("--input", "-i", type=str, help="Path to a single Markdown file")
    group.add_argument("--all", "-a", action="store_true", help="Export all policies in policies/")
    return parser.parse_args()


def main():
    args = parse_args()

    if args.all:
        pattern = os.path.join(ROOT_DIR, "policies", "**", "*.md")
        files = glob.glob(pattern, recursive=True)
        if not files:
            print("[WARN] No Markdown files found in policies/")
            return
        print(f"[INFO] Found {len(files)} policy files. Exporting to Word...\n")
        success = 0
        for f in files:
            try:
                out = markdown_to_docx(f)
                print(f"  ✅ {os.path.relpath(f, ROOT_DIR)} → {os.path.basename(out)}")
                success += 1
            except Exception as e:
                print(f"  ❌ {os.path.relpath(f, ROOT_DIR)} — Error: {e}")
        print(f"\n[DONE] {success}/{len(files)} files exported to {OUTPUT_DIR}")

    else:
        input_path = os.path.abspath(args.input)
        if not os.path.exists(input_path):
            print(f"[ERROR] File not found: {input_path}")
            sys.exit(1)
        try:
            out = markdown_to_docx(input_path)
            print(f"✅ Exported: {out}")
        except Exception as e:
            print(f"[ERROR] Export failed: {e}")
            sys.exit(1)


if __name__ == "__main__":
    main()
