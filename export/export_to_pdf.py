#!/usr/bin/env python3
"""
Export Markdown policies to PDF format.

Usage:
    python export/export_to_pdf.py --input policies/security/access_control_policy.md
    python export/export_to_pdf.py --all

Dependencies:
    pip install markdown weasyprint
    Note: WeasyPrint requires GTK runtime on Windows.
    Alternative: pip install reportlab (used as fallback)
"""

import os
import sys
import argparse
import glob
from pathlib import Path

try:
    import markdown
except ImportError:
    print("[ERROR] markdown not found. Run: pip install markdown")
    sys.exit(1)


ROOT_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUTPUT_DIR = os.path.join(ROOT_DIR, "export", "output")

# CSS for PDF styling
PDF_CSS = """
@page {
    margin: 2cm 2.5cm;
    @top-center {
        content: "ISMS & SOC 2 Policy Framework";
        font-size: 9pt;
        color: #666;
    }
    @bottom-center {
        content: "Page " counter(page) " of " counter(pages);
        font-size: 9pt;
        color: #666;
    }
}

body {
    font-family: 'Segoe UI', Arial, sans-serif;
    font-size: 11pt;
    line-height: 1.6;
    color: #333;
}

h1 {
    color: #1F497D;
    font-size: 20pt;
    border-bottom: 2px solid #1F497D;
    padding-bottom: 8px;
    margin-top: 0;
}

h2 {
    color: #2E75B6;
    font-size: 14pt;
    border-bottom: 1px solid #B8D4F0;
    padding-bottom: 4px;
    margin-top: 24px;
}

h3 {
    color: #4472C4;
    font-size: 12pt;
    margin-top: 16px;
}

table {
    width: 100%;
    border-collapse: collapse;
    margin: 16px 0;
    font-size: 10pt;
}

th {
    background-color: #2E75B6;
    color: white;
    padding: 8px 10px;
    text-align: left;
    font-weight: bold;
}

td {
    padding: 6px 10px;
    border: 1px solid #D0D0D0;
    vertical-align: top;
}

tr:nth-child(even) td {
    background-color: #F5F9FF;
}

code {
    background-color: #F4F4F4;
    padding: 2px 6px;
    border-radius: 3px;
    font-family: 'Courier New', monospace;
    font-size: 10pt;
}

pre {
    background-color: #F4F4F4;
    padding: 12px;
    border-radius: 4px;
    border-left: 4px solid #2E75B6;
    overflow-x: auto;
    font-family: 'Courier New', monospace;
    font-size: 9pt;
}

blockquote {
    border-left: 4px solid #2E75B6;
    margin: 12px 0;
    padding: 8px 16px;
    color: #555;
    background-color: #F0F6FF;
}

ul, ol {
    margin: 8px 0;
    padding-left: 24px;
}

li {
    margin: 4px 0;
}

.document-control {
    background-color: #EEF4FF;
    border: 1px solid #B8D4F0;
    border-radius: 4px;
    padding: 12px;
    margin: 16px 0;
}

hr {
    border: none;
    border-top: 1px solid #D0D0D0;
    margin: 16px 0;
}
"""

HTML_TEMPLATE = """<!DOCTYPE html>
<html>
<head>
    <meta charset="utf-8">
    <title>{title}</title>
    <style>{css}</style>
</head>
<body>
{body}
</body>
</html>
"""


def markdown_to_html(md_content: str) -> str:
    """Convert Markdown to HTML with extensions."""
    return markdown.markdown(
        md_content,
        extensions=["tables", "fenced_code", "toc", "nl2br", "attr_list"],
    )


def export_with_weasyprint(html_content: str, out_path: str):
    """Export HTML to PDF using WeasyPrint."""
    from weasyprint import HTML, CSS
    HTML(string=html_content).write_pdf(
        out_path,
        stylesheets=[CSS(string=PDF_CSS)],
    )


def export_with_reportlab(md_content: str, out_path: str):
    """Fallback: Export to PDF using reportlab (basic formatting)."""
    try:
        from reportlab.lib.pagesizes import A4
        from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
        from reportlab.lib.units import cm
        from reportlab.lib import colors
        from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle
        from reportlab.lib.enums import TA_LEFT
    except ImportError:
        print("[ERROR] Neither weasyprint nor reportlab is available.")
        print("        Install one: pip install weasyprint  OR  pip install reportlab")
        raise

    doc = SimpleDocTemplate(out_path, pagesize=A4,
                            leftMargin=2.5*cm, rightMargin=2.5*cm,
                            topMargin=2*cm, bottomMargin=2*cm)
    styles = getSampleStyleSheet()

    h1_style = ParagraphStyle("H1", parent=styles["Heading1"],
                               textColor=colors.Color(0.122, 0.286, 0.490))
    h2_style = ParagraphStyle("H2", parent=styles["Heading2"],
                               textColor=colors.Color(0.180, 0.459, 0.714))
    body_style = ParagraphStyle("Body", parent=styles["Normal"],
                                 spaceAfter=6, leading=14)

    story = []
    for line in md_content.split("\n"):
        stripped = line.strip()
        if stripped.startswith("# "):
            story.append(Paragraph(stripped[2:], h1_style))
            story.append(Spacer(1, 8))
        elif stripped.startswith("## "):
            story.append(Paragraph(stripped[3:], h2_style))
            story.append(Spacer(1, 4))
        elif stripped.startswith("### "):
            story.append(Paragraph(stripped[4:], styles["Heading3"]))
        elif stripped.startswith("- ") or stripped.startswith("* "):
            story.append(Paragraph(f"• {stripped[2:]}", body_style))
        elif stripped:
            safe = stripped.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")
            story.append(Paragraph(safe, body_style))
        else:
            story.append(Spacer(1, 4))

    doc.build(story)


def markdown_to_pdf(md_filepath: str) -> str:
    """Convert a Markdown file to PDF."""
    os.makedirs(OUTPUT_DIR, exist_ok=True)

    with open(md_filepath, "r", encoding="utf-8") as f:
        md_content = f.read()

    stem = Path(md_filepath).stem
    out_path = os.path.join(OUTPUT_DIR, f"{stem}.pdf")

    # Try WeasyPrint first
    try:
        import weasyprint  # noqa: F401
        html_body = markdown_to_html(md_content)
        full_html = HTML_TEMPLATE.format(
            title=stem.replace("_", " ").title(),
            css=PDF_CSS,
            body=html_body,
        )
        export_with_weasyprint(full_html, out_path)
        print(f"  [PDF engine] WeasyPrint")
    except ImportError:
        print(f"  [PDF engine] WeasyPrint not available, falling back to ReportLab...")
        export_with_reportlab(md_content, out_path)

    return out_path


# ---------------------------------------------------------------------------
# CLI
# ---------------------------------------------------------------------------

def parse_args():
    parser = argparse.ArgumentParser(description="Export Markdown policies to PDF")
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
        print(f"[INFO] Found {len(files)} policy files. Exporting to PDF...\n")
        success = 0
        for f in files:
            try:
                out = markdown_to_pdf(f)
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
            out = markdown_to_pdf(input_path)
            print(f"✅ Exported: {out}")
        except Exception as e:
            print(f"[ERROR] PDF export failed: {e}")
            sys.exit(1)


if __name__ == "__main__":
    main()
