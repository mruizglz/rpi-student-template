# Sphinx configuration of your report and lab log.
#
#   HTML: sphinx-build -b html docs docs/_build/html
#   PDF:  sphinx-build -M simplepdf docs docs/_build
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
DOCS = pathlib.Path(__file__).resolve().parent
REPO = DOCS.parent


def git(*args):
    """Run git in the repository; return its output, or None if it fails."""
    try:
        return subprocess.run(["git", "-C", str(REPO), *args], check=True,
                              capture_output=True, text=True).stdout.strip()
    except (OSError, subprocess.CalledProcessError):
        return None


# Version of the report = version of the repository it was built from.
# It ends in "-dirty" when there are uncommitted changes.
git_version = git("describe", "--tags", "--always", "--dirty") or "draft (built without git)"
git_date = git("log", "-1", "--format=%cs") or datetime.date.today().isoformat()

# Lab tags: one substitution per lab, used as |tag-lab0| ... |tag-lab6| in the
# text, and a table for the traceability appendix.
lab_tags = {}
for line in (git("for-each-ref", "--sort=creatordate",
                 "--format=%(refname:short) %(creatordate:short)",
                 "refs/tags/lab*") or "").splitlines():
    tag, date = line.split()
    commit = git("rev-list", "-n", "1", "--abbrev-commit", tag)
    lab_tags[tag] = (commit, date)

epilog = []
for n in range(7):
    tag = f"lab{n}"
    if tag in lab_tags:
        text = f"tag ``{tag}``, commit ``{lab_tags[tag][0]}``, {lab_tags[tag][1]}"
    else:
        text = f"tag ``{tag}``: :todo:`not in the repository yet`"
    epilog.append(f".. |tag-{tag}| replace:: {text}")

generated = DOCS / "_generated"
generated.mkdir(exist_ok=True)
rows = [f"   * - ``{t}``\n     - ``{c}``\n     - {d}" for t, (c, d) in lab_tags.items()]
(generated / "tags.rst").write_text(
    ".. list-table:: Lab tags of the repository when this report was built.\n"
    "   :name: tab-tags\n"
    "   :header-rows: 1\n\n"
    "   * - Tag\n     - Commit\n     - Date\n"
    + ("\n".join(rows) if rows else "   * - No lab tags yet.\n     -\n     -")
    + "\n", encoding="utf-8")

# =====================================================================
#  Sphinx settings (no need to edit)
# =====================================================================
project = work_title
author = author_name
copyright = f"{academic_year}, {author_name}"
version = release = git_version

extensions = ["sphinx_simplepdf", "sphinxcontrib.bibtex"]
bibtex_bibfiles = ["references.bib"]
bibtex_default_style = "plain"

exclude_patterns = ["_build", "_generated", "figures/own/README.txt"]
templates_path = []
html_static_path = ["_static"]
html_css_files = ["custom.css"]

if show_instructions:
    tags.add("instructions")  # noqa: F821  (Sphinx defines "tags")

# :todo:`text` marks what you still have to write (red in the HTML and the PDF)
rst_prolog = """
.. role:: todo
   :class: todo
"""
rst_epilog = "\n".join(epilog) + f"""
.. |git-version| replace:: ``{git_version}``
.. |git-date| replace:: {git_date}
.. |repository| replace:: {repository}
.. |author| replace:: {author_name} ({author_email}), {student_group}
"""

numfig = True
numfig_format = {
    "figure": "Figure %s",
    "table": "Table %s",
    "code-block": "Listing %s",
    "section": "Section %s",
}

# --- PDF (sphinx-simplepdf) ------------------------------------------------
simplepdf_file_name = "report.pdf"
simplepdf_vars = {
    "primary": "#2F6DB5",
    "secondary": "#2E7D4F",
    "links": "#2F6DB5",
    "cover": "#ffffff",
    "cover-bg": "#2F6DB5",
    "top-left-content": "counter(page)",
    "bottom-left-content": f'"{author_name}"',
    "bottom-right-content": f'"Version: {git_version}"',
}
html_context = {
    "docs_scope": "external",
    "cover_meta_data": f"{work_subtitle}<br>{author_name} · {student_group} · {academic_year}",
    "cover_footer": f"{course_name} · {institution}<br>"
                    f"{repository} · version {git_version} · {git_date}",
}
