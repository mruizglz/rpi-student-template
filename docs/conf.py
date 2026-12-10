# Sphinx configuration of your report and lab log.
#
#   HTML: sphinx-build -b html docs docs/_build/html
#   PDF:  sphinx-build -M simplepdf docs docs/_build
#
# You do not need to edit this file: your details are in docs/project.py.

import pathlib
import sys

# Your details are in docs/project.py (shared with the slides)
DOCS = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(DOCS))
from project import *  # noqa: E402,F401,F403

# Table of lab tags for the traceability appendix (docs/_generated/, not in git)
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

rst_prolog = RST_PROLOG
rst_epilog = rst_substitutions()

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

# =====================================================================
#  Code documentation with Doxygen (no need to edit)
# =====================================================================
# When the HTML is built, Doxygen documents the code of src/ (settings in
# the Doxyfile of the repository) and the result is copied to code/ in the
# HTML output. Its warnings (for example, functions without a comment) are
# written to docs/_build/doxygen/warnings.txt.
import os
import shutil
import subprocess as _sp

from sphinx.util import logging as _logging

_log = _logging.getLogger("doxygen")


def _run_doxygen(app):
    if app.builder.name != "html":
        return
    if shutil.which("doxygen") is None:
        _log.warning("doxygen is not installed: no code documentation "
                     "(sudo apt install doxygen)")
        return
    out = REPO / "docs" / "_build" / "doxygen"
    shutil.rmtree(out, ignore_errors=True)
    out.mkdir(parents=True)
    env = dict(os.environ, DOXYGEN_PROJECT=work_title, DOXYGEN_VERSION=git_version)
    result = _sp.run(["doxygen", "Doxyfile"], cwd=REPO, env=env,
                     capture_output=True, text=True)
    if result.returncode != 0:
        _log.warning("doxygen failed: %s", result.stderr.strip())
        return
    warnings = out / "warnings.txt"
    n = len(warnings.read_text().splitlines()) if warnings.exists() else 0
    _log.info("Doxygen: code documentation built, %d warning(s) in %s",
              n, warnings.relative_to(REPO))


def _copy_doxygen(app, exception):
    html = REPO / "docs" / "_build" / "doxygen" / "html"
    if exception is None and app.builder.name == "html" and html.is_dir():
        shutil.copytree(html, pathlib.Path(app.outdir) / "code", dirs_exist_ok=True)


def setup(app):
    app.connect("builder-inited", _run_doxygen)
    app.connect("build-finished", _copy_doxygen)
