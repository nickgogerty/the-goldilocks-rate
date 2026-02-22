#!/usr/bin/env python3
"""Generate PDF and Word versions of The Goldilocks Rate v2 using pandoc."""

import subprocess
import sys
from pathlib import Path

BASEDIR = Path("/Users/nickgogerty/Desktop/Network economics goldilocks/the-goldilocks-rate")
INPUT = BASEDIR / "docs" / "goldilocks_complete_v2.md"
PDF_OUT = BASEDIR / "The_Goldilocks_Rate_v2.pdf"
DOCX_OUT = BASEDIR / "The_Goldilocks_Rate_v2.docx"
PANDOC = "/usr/local/bin/pandoc"

def run(cmd, desc):
    print(f">>> {desc}")
    print(f"    Command: {' '.join(cmd)}")
    result = subprocess.run(cmd, capture_output=True, text=True, timeout=300)
    if result.returncode == 0:
        print(f"    SUCCESS")
    else:
        print(f"    FAILED (rc={result.returncode})")
        if result.stderr:
            print(f"    stderr: {result.stderr[:500]}")
    return result.returncode == 0

# Generate Word doc
run([
    PANDOC, str(INPUT),
    "-o", str(DOCX_OUT),
    "--toc", "--toc-depth=2",
    "-V", "title=The Goldilocks Rate",
    "-V", "subtitle=How a Made-Up Number Became the Most Important Rule in Economics",
    "-V", "author=Nick Gogerty",
], "Generating Word document")

# Try PDF with xelatex
ok = run([
    PANDOC, str(INPUT),
    "-o", str(PDF_OUT),
    "--pdf-engine=xelatex",
    "-V", "geometry:margin=1in",
    "-V", "mainfont=Georgia",
    "-V", "fontsize=11pt",
    "-V", "title=The Goldilocks Rate",
    "-V", "subtitle=How a Made-Up Number Became the Most Important Rule in Economics",
    "-V", "author=Nick Gogerty",
    "--toc", "--toc-depth=2",
], "Generating PDF with xelatex")

if not ok:
    ok = run([
        PANDOC, str(INPUT),
        "-o", str(PDF_OUT),
        "--pdf-engine=pdflatex",
        "-V", "geometry:margin=1in",
        "-V", "fontsize=11pt",
        "-V", "title=The Goldilocks Rate",
        "-V", "author=Nick Gogerty",
        "--toc", "--toc-depth=2",
    ], "Trying PDF with pdflatex")

if not ok:
    html_out = BASEDIR / "The_Goldilocks_Rate_v2.html"
    run([
        PANDOC, str(INPUT),
        "-o", str(html_out),
        "--standalone",
        "--toc", "--toc-depth=2",
        "-V", "title=The Goldilocks Rate",
        "-V", "author=Nick Gogerty",
    ], "Generating HTML (for manual PDF conversion)")

    # Try textutil or wkhtmltopdf for PDF
    ok = run([
        "textutil", "-convert", "pdf", str(html_out),
        "-output", str(PDF_OUT),
    ], "Converting HTML to PDF with textutil")

    if not ok:
        print(f"\nHTML file created at: {html_out}")
        print("Convert to PDF manually using Preview or another tool.")

# Report results
print("\n=== Results ===")
for f in [DOCX_OUT, PDF_OUT]:
    if f.exists():
        size = f.stat().st_size
        print(f"  {f.name}: {size:,} bytes ({size/1024/1024:.1f} MB)")
    else:
        print(f"  {f.name}: NOT GENERATED")
