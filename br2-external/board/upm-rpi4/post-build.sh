#!/bin/sh
# Runs after the root filesystem is assembled, before the image is made.
# $1 = TARGET_DIR (the future root filesystem).
set -eu
TARGET_DIR="$1"
REPO="$BR2_EXTERNAL_UPM_RPI_PATH/.."

# Record which commit of your repository and of Buildroot this image comes
# from. On the board: cat /etc/upm-build-info
VERSION=$(git -C "$REPO" describe --tags --always --dirty 2>/dev/null || echo unknown)
BR=$(git -C "$REPO/buildroot" describe --tags --always 2>/dev/null || echo unknown)
{
  echo "UPM_BUILD=$VERSION"
  echo "BUILDROOT=$BR"
  echo "DATE=$(date -u +%Y-%m-%dT%H:%MZ)"
} > "$TARGET_DIR/etc/upm-build-info"

# Show the version at login
echo "UPM RPi4 - $VERSION" > "$TARGET_DIR/etc/issue"
