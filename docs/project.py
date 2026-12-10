# Your details, used by the report (docs/) and by the slides (slides/).
#
# Only the section "YOUR DETAILS" needs to be edited.

import datetime
import pathlib
import subprocess

# =====================================================================
#  YOUR DETAILS
# =====================================================================
author_name = "First-name Last-name"
author_email = "first.last@alumnos.upm.es"
student_group = "Lab session X010203A"
work_title = "Embedded Linux System with Buildroot for the Raspberry Pi 4"
work_subtitle = "Acceleration and colour measurement with I2C sensors"
repository = "https://github.com/USER/X010203A-rpi-name.surname"

course_name = "Embedded Systems Design with Raspberry Pi"
institution = "ETSI de Sistemas de Telecomunicación · Universidad Politécnica de Madrid"
academic_year = "2026/27"

# True  = show the "Instructions" boxes of the template (while you write)
# False = hide them (the version you submit)
show_instructions = True

# =====================================================================
#  Information taken from git (do not edit)
# =====================================================================
REPO = pathlib.Path(__file__).resolve().parent.parent


def git(*args):
    """Run git in the repository; return its output, or None if it fails."""
    try:
        return subprocess.run(["git", "-C", str(REPO), *args], check=True,
                              capture_output=True, text=True).stdout.strip()
    except (OSError, subprocess.CalledProcessError):
        return None


# Version = version of the repository it was built from ("-dirty" when there
# are uncommitted changes).
git_version = git("describe", "--tags", "--always", "--dirty") or "draft (built without git)"
git_date = git("log", "-1", "--format=%cs") or datetime.date.today().isoformat()

# Lab tags: {"lab0": (commit, date), ...}
lab_tags = {}
for _line in (git("for-each-ref", "--sort=creatordate",
                  "--format=%(refname:short) %(creatordate:short)",
                  "refs/tags/lab*") or "").splitlines():
    _tag, _date = _line.split()
    lab_tags[_tag] = (git("rev-list", "-n", "1", "--abbrev-commit", _tag), _date)


def rst_substitutions():
    """reStructuredText substitutions shared by the report and the slides."""
    lines = []
    for n in range(5):
        tag = f"lab{n}"
        if tag in lab_tags:
            text = f"tag ``{tag}``, commit ``{lab_tags[tag][0]}``, {lab_tags[tag][1]}"
        else:
            text = f"tag ``{tag}``: :todo:`not in the repository yet`"
        lines.append(f".. |tag-{tag}| replace:: {text}")
    lines += [
        f".. |git-version| replace:: ``{git_version}``",
        f".. |git-date| replace:: {git_date}",
        f".. |repository| replace:: {repository}",
        f".. |author| replace:: {author_name} ({author_email}), {student_group}",
        f".. |author-name| replace:: {author_name}",
        f".. |work-title| replace:: {work_title}",
        f".. |work-subtitle| replace:: {work_subtitle}",
        f".. |course| replace:: {course_name}",
        f".. |group-year| replace:: {student_group} · {academic_year}",
    ]
    return "\n".join(lines) + "\n"


# :todo:`text` marks what you still have to write (red)
RST_PROLOG = """
.. role:: todo
   :class: todo
"""
