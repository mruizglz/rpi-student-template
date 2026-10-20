#!/usr/bin/env bash
# Compiles the report and the slides locally (needs TeX Live with latexmk
# and biber). The PDFs are left in latex/build/.
set -euo pipefail

REPO="$(git rev-parse --show-toplevel)"
"$REPO/scripts/latex-build-info.sh"
cd "$REPO/latex"
for doc in report slides; do
  latexmk -outdir=build -interaction=nonstopmode -halt-on-error "$doc.tex"
done
echo "PDFs in latex/build/: report.pdf, slides.pdf"
