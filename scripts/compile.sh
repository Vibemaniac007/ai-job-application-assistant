#!/usr/bin/env bash
set -euo pipefail

if [ "$#" -ne 1 ]; then
  echo "Usage: ./scripts/compile.sh path/to/file.tex"
  exit 1
fi

TEX_FILE="$1"
TEX_DIR="$(dirname "$TEX_FILE")"
TEX_NAME="$(basename "$TEX_FILE")"

if [ ! -f "$TEX_FILE" ]; then
  echo "File not found: $TEX_FILE"
  exit 2
fi

if command -v latexmk >/dev/null 2>&1; then
  # latexmk is preferred because it reruns LaTeX as many times as needed.
  latexmk -pdf -interaction=nonstopmode -halt-on-error "$TEX_FILE"
elif command -v pdflatex >/dev/null 2>&1; then
  # Fallback for smaller LaTeX installations.
  (
    cd "$TEX_DIR"
    pdflatex -interaction=nonstopmode -halt-on-error "$TEX_NAME"
    pdflatex -interaction=nonstopmode -halt-on-error "$TEX_NAME"
  )
else
  echo "No LaTeX compiler found. Install MacTeX or BasicTeX first."
  exit 127
fi
