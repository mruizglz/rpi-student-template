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
| `src/accel-mpu/` | Your Lab 1 program: reads the accelerometer over I2C |
| `scripts/build.sh` | Runs Buildroot with the right options and saves the configuration |
| `scripts/flash.sh` | Writes the image to a micro-SD card with safety checks |
| `.vscode/` | Tasks (build, cross-compile, flash) and remote debugging with gdbserver |
| `docs/` | **Your lab log and your report**, written with Sphinx (reStructuredText); builds a PDF |
| `docs/lablog.rst` | Your lab log: write in it at the end of **every** session |
| `docs/report/` | The chapters of the report |
| `docs/project.py` | Your details (name, group, title, repository), used by the report and the slides |
| `slides/` | **Your presentation**, written with Sphinx (reveal.js): you present it from the browser |
| `requirements.txt` | Python packages to build the report and the slides |
| `Doxyfile` | Settings of the code documentation (Doxygen) |
| `.github/workflows/` | Automatic build of the PDFs, the code documentation and the cppcheck report |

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

## Lab log, report and slides (Sphinx)

The lab log, the report and the presentation are written in reStructuredText
(`.rst`) and built with Sphinx:

| Folder | What | Build |
| --- | --- | --- |
| `docs/` | Lab log and report | HTML to read while you write, and the PDF you submit |
| `slides/` | Presentation (about 10 slides) | HTML (reveal.js) that you present from the browser |

Install the tools once (in a Python virtual environment):

```
sudo apt install python3-venv
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

Build (run `source .venv/bin/activate` first in every new terminal):

```
sphinx-build -b html docs docs/_build/html                # report: open docs/_build/html/index.html
sphinx-build -M simplepdf docs docs/_build                # report PDF: docs/_build/simplepdf/report.pdf
sphinx-build -b revealjs slides slides/_build/revealjs    # slides: open slides/_build/revealjs/index.html
```

- Put your details in `docs/project.py` (section *YOUR DETAILS*): the report and
  the slides take them from there.
- Write in `docs/lablog.rst` at the end of every session, and commit it with your code.
- The *Instructions* boxes explain what to write; text in red, written as
  `` :todo:`...` ``, is still to be written. Before you submit, set
  `show_instructions = False` in `docs/project.py`.
- Your screenshots go in `docs/figures/own/`; the course diagrams are in
  `docs/figures/course/`. The slides use the same folders.
- The PDFs show the git version they were built from. The traceability appendix
  of the report lists your lab tags and includes your Buildroot configuration.

### Presenting the slides

Open `slides/_build/revealjs/index.html` in the browser and press **F** for full
screen. Arrows move between slides; **S** opens the speaker view, with the notes
you write with `.. revealjs-notes::` and a timer. Every title underlined with
`-----` in `slides/index.rst` is a new slide.

The **PDF of the slides** is made by GitHub Actions (with DeckTape) and is in the
release of each tag. If you need it on your PC, open the slides with
`index.html?print-pdf` at the end of the address and print them to PDF from the
browser (Chrome works best).

## Code documentation (Doxygen) and code checks (cppcheck)

**Comment your code for Doxygen.** Every file starts with a `/** @file ... */`
comment (Doxygen ignores files without it), and every function, constant and
`struct` that other files use gets a `/** ... */` comment, usually in the `.h`:

```c
/**
 * @file mpu6000.h
 * @brief Access to the MPU-6000 accelerometer over I2C.
 * @author First-name Last-name
 */

#define MPU_ADDR 0x68   /**< I2C address of the sensor (AD0 low). */

/**
 * @brief Reads the three axes of the accelerometer.
 *
 * @param fd       File descriptor of /dev/i2c-1.
 * @param[out] g   Acceleration of X, Y and Z, in g.
 * @return 0 on success, -1 if the I2C transaction fails.
 */
int mpu_read_accel(int fd, double g[3]);
```

The documentation is built with the HTML of the report: install Doxygen once
(`sudo apt install doxygen`), run `sphinx-build -b html docs docs/_build/html`
and follow the link *Documentation of the code (Doxygen)* of the report. The
`Doxyfile` has the settings; you do not need to change it. Functions without a
comment are listed in `docs/_build/doxygen/warnings.txt`.

**Check your code with cppcheck**, a static analyser that finds mistakes such
as reading out of an array or forgetting to free memory, without running the
program:

```
sudo apt install cppcheck
cppcheck --enable=warning,style,performance,portability --inline-suppr src
```

**On GitHub**, every push runs both tools. In the page of the run (*Actions*)
the summary shows the cppcheck findings, and *Artifacts* has a zip with the
PDFs, the code documentation and the cppcheck report (text and HTML). For a
tag, the same files are in its *Release*.

## Wi-Fi password

Copy `br2-external/board/upm-rpi4/rootfs-overlay/etc/wpa_supplicant.conf.example`
to `wpa_supplicant.conf` in the same folder and fill it in. That file is in
`.gitignore`: passwords never go into git.

## Tags

| Tag | When |
| --- | --- |
| `lab0` … `lab4` | At the end of each lab |
| `submission` | Final submission: report (`docs/`) and presentation (`slides/`) |

```
git tag lab2
git push origin lab2
```
