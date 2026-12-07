# Student repository · Embedded Systems Design with Raspberry Pi

This repository is your workspace for the whole course. Everything you submit
comes from here, and each submission matches a git tag.

## Getting started

```
git clone --recurse-submodules <your-repository-url>
cd <repository>
scripts/build.sh            # first build: about 1 hour, needs ~15 GB free
scripts/flash.sh            # lists the SD cards; then scripts/flash.sh /dev/sdX
```

If you cloned without `--recurse-submodules`, `scripts/build.sh` fetches Buildroot for you.

## What is in it

| Folder / file | Contents |
| --- | --- |
| `buildroot/` | Buildroot, as a git submodule pinned to tag **2025.02.20** (LTS). Do not edit it. |
| `br2-external/` | **Your** Buildroot customisation (everything you change goes here) |
| `br2-external/configs/upm_rpi4_defconfig` | The system configuration. `scripts/build.sh` saves `menuconfig` changes here |
| `br2-external/board/upm-rpi4/` | `config.txt` for the boot partition, `linux.fragment` (kernel changes), `post-build.sh`, `rootfs-overlay/` (files copied to the root filesystem) |
| `br2-external/package/accel-mpu/` | Buildroot package for your program (Lab 5) |
| `src/accel-mpu/` | Your Lab 1 program: reads the accelerometer over I2C |
| `scripts/build.sh` | Runs Buildroot with the right options and saves the configuration |
| `scripts/flash.sh` | Writes the image to a micro-SD card with safety checks |
| `.vscode/` | Tasks (build, cross-compile, flash) and remote debugging with gdbserver |
| `latex/` | Report and presentation in LaTeX (see `latex/README.md`) |
| `LABLOG.md` | Your lab log: three lines per lab |
| `.github/workflows/` | Automatic build of the PDFs |

`output/` (build results) and `dl/` (downloads) are created by the build and are
never committed: everything in them can be rebuilt from what is in git.

## Daily workflow

```
scripts/build.sh menuconfig       # change the configuration
scripts/build.sh                  # rebuild; the configuration is saved in br2-external/
git diff                          # review what changed
git commit -am "lab3: enable wpa_supplicant"
```

Kernel changes made with `scripts/build.sh linux-menuconfig` are not saved
automatically: copy the `CONFIG_...` lines you changed into
`br2-external/board/upm-rpi4/linux.fragment`.

Every image records which commit it was built from. On the board:

```
cat /etc/upm-build-info
```

## Wi-Fi password

Copy `br2-external/board/upm-rpi4/rootfs-overlay/etc/wpa_supplicant.conf.example`
to `wpa_supplicant.conf` in the same folder and fill it in. That file is in
`.gitignore`: passwords never go into git.

## Tags

| Tag | When |
| --- | --- |
| `lab0` … `lab6` | At the end of each lab |
| `submission` | Final submission: report and presentation |

```
git tag lab2
git push origin lab2
```
