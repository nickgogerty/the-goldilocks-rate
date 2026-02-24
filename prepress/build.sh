#!/usr/bin/env bash
# Build script for The Goldilocks Rate — three output formats
# Usage: ./build.sh [digital|prepress|kdp|all]

set -e

XELATEX="$HOME/Library/TinyTeX/bin/universal-darwin/xelatex"
MAKEINDEX="$HOME/Library/TinyTeX/bin/universal-darwin/makeindex"

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
cd "$SCRIPT_DIR"

MODE="${1:-digital}"

build_one() {
    local mode="$1"
    local jobname="goldilocks_${mode}"
    echo "=== Building $mode PDF ==="
    echo "  Pass 1..."
    "$XELATEX" -interaction=nonstopmode -halt-on-error \
        -jobname="$jobname" \
        "\def\buildmode{$mode}\input{goldilocks_book.tex}" \
        2>&1 | tail -5

    # Build index if .idx exists
    if [ -f "${jobname}.idx" ]; then
        echo "  Building index..."
        "$MAKEINDEX" "${jobname}.idx" 2>&1 | tail -2
    fi

    echo "  Pass 2 (cross-references)..."
    "$XELATEX" -interaction=nonstopmode \
        -jobname="$jobname" \
        "\def\buildmode{$mode}\input{goldilocks_book.tex}" \
        2>&1 | tail -5

    echo "  Pass 3 (final)..."
    "$XELATEX" -interaction=nonstopmode \
        -jobname="$jobname" \
        "\def\buildmode{$mode}\input{goldilocks_book.tex}" \
        2>&1 | tail -5

    if [ -f "${jobname}.pdf" ]; then
        local size=$(du -h "${jobname}.pdf" | cut -f1)
        local pages=$(python3 -c "
import subprocess
r = subprocess.run(['mdls', '-name', 'kMDItemNumberOfPages', '${jobname}.pdf'], capture_output=True, text=True)
print(r.stdout.split('=')[-1].strip())
" 2>/dev/null || echo "?")
        echo "  SUCCESS: ${jobname}.pdf ($size, $pages pages)"
    else
        echo "  FAILED: no PDF produced"
    fi
}

if [ "$MODE" = "all" ]; then
    build_one digital
    build_one prepress
    build_one kdp
    echo ""
    echo "=== All builds complete ==="
    echo "Outputs:"
    ls -la goldilocks_*.pdf 2>/dev/null || echo "  No PDFs found"
else
    build_one "$MODE"
fi
