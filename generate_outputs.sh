#!/bin/bash
# Generate PDF and Word versions of The Goldilocks Rate v2
# Run from the project root directory

set -e

BASEDIR="/Users/nickgogerty/Desktop/Network economics goldilocks/the-goldilocks-rate"
INPUT="$BASEDIR/docs/goldilocks_complete_v2.md"
PDF_OUT="$BASEDIR/The_Goldilocks_Rate_v2.pdf"
DOCX_OUT="$BASEDIR/The_Goldilocks_Rate_v2.docx"

echo "=== Generating Word document ==="
/usr/local/bin/pandoc "$INPUT" \
  -o "$DOCX_OUT" \
  --toc --toc-depth=2 \
  -V title="The Goldilocks Rate" \
  -V subtitle="How a Made-Up Number Became the Most Important Rule in Economics" \
  -V author="Nick Gogerty"

echo "Word doc created: $DOCX_OUT"

echo "=== Generating PDF (trying xelatex) ==="
/usr/local/bin/pandoc "$INPUT" \
  -o "$PDF_OUT" \
  --pdf-engine=xelatex \
  -V geometry:margin=1in \
  -V mainfont="Georgia" \
  -V fontsize=11pt \
  -V title="The Goldilocks Rate" \
  -V subtitle="How a Made-Up Number Became the Most Important Rule in Economics" \
  -V author="Nick Gogerty" \
  --toc --toc-depth=2 2>/dev/null || {
    echo "xelatex not available, trying pdflatex..."
    /usr/local/bin/pandoc "$INPUT" \
      -o "$PDF_OUT" \
      --pdf-engine=pdflatex \
      -V geometry:margin=1in \
      -V fontsize=11pt \
      -V title="The Goldilocks Rate" \
      -V author="Nick Gogerty" \
      --toc --toc-depth=2 2>/dev/null || {
        echo "pdflatex not available, trying HTML intermediary..."
        /usr/local/bin/pandoc "$INPUT" \
          -o "$BASEDIR/temp_book.html" \
          --standalone --toc --toc-depth=2 \
          -V title="The Goldilocks Rate" \
          -V author="Nick Gogerty"
        echo "HTML generated. Convert to PDF manually or use:"
        echo "  textutil -convert pdf '$BASEDIR/temp_book.html'"
    }
}

echo "=== Done ==="
ls -lh "$PDF_OUT" "$DOCX_OUT" 2>/dev/null || echo "Some outputs may not have been generated"
