#!/usr/bin/env bash
# Build The Goldilocks Rate as PDF.
# Usage: ./build.sh [digital|prepress|kdp|all]     (default: digital)
# Needs XeLaTeX with memoir, unicode-math and the TeX Gyre fonts.
set -euo pipefail
cd "$(dirname "${BASH_SOURCE[0]}")"

XELATEX="${XELATEX:-$(command -v xelatex || true)}"
[ -n "$XELATEX" ] || XELATEX="$HOME/Library/TinyTeX/bin/universal-darwin/xelatex"

build_one() {
    local mode="$1" job="goldilocks_$1" pass
    for pass in 1 2 3; do
        if ! "$XELATEX" -interaction=nonstopmode -halt-on-error -jobname="$job" \
            "\def\buildmode{$mode}\input{goldilocks_book.tex}" > "$job.out" 2>&1; then
            echo "$mode: pass $pass failed" >&2
            tail -30 "$job.out" >&2
            return 1
        fi
    done
    grep -E 'Output written' "$job.log"
    # Anything unresolved is a mistake in the text.
    if grep -E 'undefined|multiply defined' "$job.log"; then return 1; fi
}

case "${1:-digital}" in
    all) for m in digital prepress kdp; do build_one "$m"; done ;;
    digital|prepress|kdp) build_one "$1" ;;
    *) echo "Usage: $0 [digital|prepress|kdp|all]" >&2; exit 2 ;;
esac
