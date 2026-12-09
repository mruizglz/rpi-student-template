#!/usr/bin/env bash
# Brings your Overleaf work back into git.
#   In Overleaf: Menu > Download > Source  (you get a .zip)
#   Then:        scripts/overleaf-unpack.sh ~/Downloads/<project>.zip
# With Overleaf git integration you can pass a cloned folder instead:
#                scripts/overleaf-unpack.sh /tmp/overleaf-clone
#
# It replaces latex/ with the zip contents (except latex/generated/, which
# git does not track), shows what changed, and leaves the commit to you.
set -euo pipefail

ZIP="${1:?usage: scripts/overleaf-unpack.sh <zip or folder from Overleaf> [--force]}"
[ -e "$ZIP" ] || { echo "No such file or folder: $ZIP" >&2; exit 1; }
ZIP="$(cd "$(dirname "$ZIP")" && pwd)/$(basename "$ZIP")"

REPO="$(git rev-parse --show-toplevel)"
cd "$REPO"

if ! git diff --quiet -- latex || ! git diff --cached --quiet -- latex \
   || [ -n "$(git ls-files --others --exclude-standard -- latex)" ]; then
  echo "latex/ has changes that are not committed. Commit or discard them first:" >&2
  git status --short -- latex >&2
  exit 1
fi

TMP="$(mktemp -d)"
trap 'rm -rf "$TMP"' EXIT
if [ -d "$ZIP" ]; then
  cp -a "$ZIP"/. "$TMP"/
  rm -rf "$TMP/.git"
else
  unzip -q "$ZIP" -d "$TMP"
fi

# Overleaf zips have the files at the top level; accept one wrapping folder too
SRC="$TMP"
if [ ! -f "$SRC/slides.tex" ] && [ "$(find "$SRC" -mindepth 1 -maxdepth 1 | wc -l)" -eq 1 ]; then
  SRC="$(find "$SRC" -mindepth 1 -maxdepth 1 -type d)"
fi
[ -f "$SRC/slides.tex" ] || { echo "The zip does not contain slides.tex: is it the right project?" >&2; exit 1; }

# Three-way check, file by file:
#   BASE = what Overleaf had at the last sync (or when the project was packed)
#   GIT  = latex/ in the current commit
#   OVL  = what you just downloaded
# A file is a conflict if it changed in git since BASE and Overleaf does not
# already have that same version: copying the zip would undo the git change.
SNAP="$(git rev-parse --git-dir)/overleaf-snapshot"
BASEDIR="$(mktemp -d)"; GITDIR="$(mktemp -d)"
trap 'rm -rf "$TMP" "$BASEDIR" "$GITDIR"' EXIT
BASE="$(cat "$SRC/generated/overleaf-base" 2>/dev/null || true)"
rm -rf "$SRC/generated" "$SRC/build"
git archive HEAD latex | tar -x -C "$GITDIR"
if [ -d "$SNAP" ]; then
  cp -a "$SNAP"/. "$BASEDIR"/
elif [ -n "$BASE" ] && git cat-file -e "$BASE" 2>/dev/null; then
  git archive "$BASE" latex | tar -x -C "$BASEDIR" --strip-components=1
else
  BASEDIR=""   # nothing to compare with: first sync of a project packed elsewhere
fi

if [ "${2:-}" != "--force" ] && [ -n "$BASEDIR" ]; then
  CONFLICTS=()
  while IFS= read -r rel; do
    g="$GITDIR/latex/$rel"; b="$BASEDIR/$rel"; o="$SRC/$rel"
    same() { if [ -e "$1" ] || [ -e "$2" ]; then cmp -s "$1" "$2" 2>/dev/null; else return 0; fi; }
    if ! same "$g" "$b" && ! same "$o" "$g"; then CONFLICTS+=("latex/$rel"); fi
  done < <( { (cd "$GITDIR/latex" && find . -type f); (cd "$BASEDIR" && find . -type f); } \
            | sed 's|^\./||' | grep -v -e '^generated/' -e '^build/' | sort -u )
  if [ "${#CONFLICTS[@]}" -gt 0 ]; then
    echo "These files changed in git since your last Overleaf sync," >&2
    echo "and the Overleaf copy does not have those changes:" >&2
    printf '  %s\n' "${CONFLICTS[@]}" >&2
    echo >&2
    echo "Unpacking would undo them. Copy those changes into Overleaf first, or" >&2
    echo "start a fresh Overleaf project with scripts/overleaf-pack.sh." >&2
    echo "To overwrite anyway: scripts/overleaf-unpack.sh \"$1\" --force" >&2
    exit 1
  fi
fi

# latex/ becomes exactly what Overleaf has, except the folders git ignores
find latex -mindepth 1 -maxdepth 1 ! -name generated ! -name build -exec rm -rf {} +
cp -a "$SRC"/. latex/

# this is now the last version seen from Overleaf
rm -rf "$SNAP" && mkdir -p "$SNAP" && cp -a "$SRC"/. "$SNAP"/

echo
echo "Changes brought from Overleaf:"
git status --short -- latex
echo
echo "Review them with 'git diff latex', then commit, for example:"
echo "  git add latex && git commit -m \"slides: <what you changed>\""
