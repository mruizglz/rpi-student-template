#!/usr/bin/env bash
# Compiles the slides locally (needs TeX Live with latexmk).
# The PDF is left in latex/build/. The report is built with Sphinx (docs/).
set -euo pipefail

REPO="$(git rev-parse --show-toplevel)"
"$REPO/scripts/latex-build-info.sh"
cd "$REPO/latex"
latexmk -outdir=build -interaction=nonstopmode -halt-on-error slides.tex
echo "PDF in latex/build/slides.pdf"
