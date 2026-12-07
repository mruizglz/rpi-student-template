#!/bin/bash
# Writes output/images/sdcard.img to a micro-SD card, with safety checks.
#
#   scripts/flash.sh            list the removable disks
#   scripts/flash.sh /dev/sdX   write the image to /dev/sdX
#
# Writing to the wrong disk destroys it. This script only accepts removable
# disks with no mounted system partitions, and asks you to type the name.
set -euo pipefail

ROOT=$(git rev-parse --show-toplevel)
IMG="$ROOT/output/images/sdcard.img"
DEV="${1:-}"

list() { lsblk -d -o NAME,SIZE,RM,TRAN,MODEL | awk 'NR==1 || $3==1'; }

if [ -z "$DEV" ]; then
  echo "Removable disks (RM=1). Insert the card and look for it here:"
  list
  echo; echo "Then: $0 /dev/<name>"
  exit 0
fi

[ -f "$IMG" ] || { echo "No image at $IMG. Run scripts/build.sh first."; exit 1; }
[ -b "$DEV" ] || { echo "$DEV is not a block device."; exit 1; }
case "$DEV" in *[0-9]) case "$DEV" in /dev/mmcblk*|/dev/nvme*) ;; *)
  echo "$DEV looks like a partition. Give the whole disk, e.g. /dev/sdb."; exit 1;; esac;; esac
NAME=$(basename "$DEV")
if [ "$(cat "/sys/block/$NAME/removable" 2>/dev/null || echo 0)" != 1 ] && [[ "$NAME" != mmcblk* ]]; then
  echo "$DEV is not a removable disk. Refusing to write to it."; exit 1
fi
if lsblk -no MOUNTPOINT "$DEV" | grep -qE '^/(boot|home)?$'; then
  echo "$DEV holds a system partition. Refusing to write to it."; exit 1
fi

lsblk -o NAME,SIZE,MODEL,MOUNTPOINT "$DEV"
echo
echo "Image: $IMG ($(du -h "$IMG" | cut -f1)), from $(git -C "$ROOT" describe --tags --always --dirty)"
echo "EVERYTHING on $DEV will be erased."
read -r -p "Type the disk name ($NAME) to continue: " ans
[ "$ans" = "$NAME" ] || { echo "Cancelled."; exit 1; }

for p in $(lsblk -nlo NAME "$DEV" | tail -n +2); do sudo umount "/dev/$p" 2>/dev/null || true; done
sudo dd if="$IMG" of="$DEV" bs=4M conv=fsync status=progress
sync
echo "Done. You can remove the card."
