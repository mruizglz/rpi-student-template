#!/bin/bash
# Builds the system with Buildroot. Run it from anywhere inside the repository.
#
#   scripts/build.sh                 build everything (first time: about 1 hour)
#   scripts/build.sh menuconfig      change the Buildroot configuration
#   scripts/build.sh linux-menuconfig  change the kernel configuration
#   scripts/build.sh <target>        any other Buildroot target, e.g. accel-mpu-rebuild
#   scripts/build.sh reconfigure     start again from configs/upm_rpi4_defconfig
#
# After every run the configuration is saved back into br2-external/configs/
# (savedefconfig), so "git diff" shows what you changed and you can commit it.
# output/ is never committed: it can always be rebuilt from git.
set -euo pipefail

ROOT=$(git rev-parse --show-toplevel)
cd "$ROOT"
DEFCONFIG=upm_rpi4_defconfig
OUT="$ROOT/output"
export BR2_DL_DIR="$ROOT/dl"      # downloads are kept between rebuilds

# Buildroot is a submodule pinned to one tag: fetch it if it is missing
if [ ! -e buildroot/Makefile ]; then
  echo ">> Fetching Buildroot (git submodule)..."
  git submodule update --init buildroot
fi
if ! git submodule status buildroot | grep -q '^ '; then
  echo "!! buildroot/ is not at the commit recorded in this repository."
  echo "   Run: git submodule update buildroot"
  exit 1
fi

br() { make -C "$ROOT/buildroot" O="$OUT" BR2_EXTERNAL="$ROOT/br2-external" "$@"; }

if [ ! -f "$OUT/.config" ] || [ "${1:-}" = reconfigure ]; then
  echo ">> Loading configs/$DEFCONFIG"
  br "$DEFCONFIG"
  [ "${1:-}" = reconfigure ] && shift
fi

br "$@"

br savedefconfig BR2_DEFCONFIG="$ROOT/br2-external/configs/$DEFCONFIG"
if ! git diff --quiet -- br2-external/configs; then
  echo ">> The Buildroot configuration changed. Review and commit it:"
  git --no-pager diff --stat -- br2-external/configs
fi
if [ -f "$OUT/images/sdcard.img" ] && [ $# -eq 0 ]; then
  echo ">> Image ready: output/images/sdcard.img   (write it with scripts/flash.sh)"
fi
