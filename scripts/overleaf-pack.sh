#!/usr/bin/env bash
# Packs latex/ into overleaf-upload.zip, ready for Overleaf:
#   New project > Upload project > choose overleaf-upload.zip
# The zip includes latex/generated/, so the Overleaf PDF shows the git
# version of the moment you packed it.
set -euo pipefail

REPO="$(git rev-parse --show-toplevel)"
cd "$REPO"
"$REPO/scripts/latex-build-info.sh"
# Remember what Overleaf starts with, for overleaf-unpack.sh:
#  - the commit, inside the zip (works from any computer)
#  - an exact copy, in .git/ (local only, never committed)
git rev-parse HEAD > "$REPO/latex/generated/overleaf-base"
SNAP="$(git rev-parse --git-dir)/overleaf-snapshot"
rm -rf "$SNAP" && mkdir -p "$SNAP"
(cd latex && tar --exclude=./generated --exclude=./build -cf - .) | (cd "$SNAP" && tar -xf -)

ZIP="$REPO/overleaf-upload.zip"
rm -f "$ZIP"
(cd latex && zip -qr "$ZIP" . -x 'build/*' '*.aux' '*.log' '*.out' '*.toc' '*.bbl' '*.bcf' \
    '*.blg' '*.run.xml' '*.fls' '*.fdb_latexmk' '*.synctex.gz' '*.nav' '*.snm' '*.vrb' '*.pdf~')
echo "Created $(basename "$ZIP"). In Overleaf: New project > Upload project."
