#!/usr/bin/env python3
"""Extract inline SVGs from HTML graphic files and convert to standalone SVG + PDF."""

import re
import subprocess
from pathlib import Path

GRAPHICS_DIR = Path(__file__).parent.parent / "assets" / "graphics"
SVG_OUT = Path(__file__).parent.parent / "assets" / "graphics-pdf"
SVG_OUT.mkdir(parents=True, exist_ok=True)

# Find rsvg-convert
RSVG = "/usr/local/bin/rsvg-convert"

results = {"extracted": 0, "converted": 0, "errors": []}

for html_file in sorted(GRAPHICS_DIR.glob("*.html")):
    stem = html_file.stem
    content = html_file.read_text(encoding="utf-8")

    # Extract SVG element(s)
    svg_matches = re.findall(r'(<svg[^>]*>.*?</svg>)', content, re.DOTALL)

    if not svg_matches:
        results["errors"].append(f"{stem}: no SVG found")
        continue

    # Take the first (main) SVG
    svg_content = svg_matches[0]

    # Ensure xmlns is present
    if 'xmlns=' not in svg_content:
        svg_content = svg_content.replace('<svg', '<svg xmlns="http://www.w3.org/2000/svg"', 1)

    # Extract title from HTML for metadata
    title_match = re.search(r'<title>(.*?)</title>', content)
    title = title_match.group(1) if title_match else stem

    # Extract figure label
    fig_label_match = re.search(r'class="fig-label">(.*?)<', content)
    fig_label = fig_label_match.group(1) if fig_label_match else ""

    # Extract caption
    caption_match = re.search(r'class="caption">(.*?)</p>', content, re.DOTALL)
    caption = ""
    if caption_match:
        caption = re.sub(r'<[^>]+>', '', caption_match.group(1)).strip()

    # Write standalone SVG
    svg_path = SVG_OUT / f"{stem}.svg"
    svg_path.write_text(svg_content, encoding="utf-8")
    results["extracted"] += 1

    # Convert to PDF using rsvg-convert
    pdf_path = SVG_OUT / f"{stem}.pdf"
    try:
        subprocess.run(
            [RSVG, "-f", "pdf", "-o", str(pdf_path), str(svg_path)],
            check=True, capture_output=True, text=True, timeout=30
        )
        results["converted"] += 1
    except subprocess.CalledProcessError as e:
        results["errors"].append(f"{stem}: rsvg-convert failed: {e.stderr[:200]}")
    except FileNotFoundError:
        results["errors"].append(f"{stem}: rsvg-convert not found")
        break

    # Write metadata file for LaTeX integration
    meta_path = SVG_OUT / f"{stem}.meta"
    meta_path.write_text(
        f"title: {title}\n"
        f"label: {fig_label}\n"
        f"caption: {caption}\n",
        encoding="utf-8"
    )

print(f"\nSVG Extraction Results:")
print(f"  Extracted: {results['extracted']}")
print(f"  Converted to PDF: {results['converted']}")
if results["errors"]:
    print(f"  Errors ({len(results['errors'])}):")
    for e in results["errors"]:
        print(f"    - {e}")
else:
    print(f"  Errors: none")
