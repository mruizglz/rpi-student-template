# Sphinx configuration of your presentation (reveal.js slides).
#
#   sphinx-build -b revealjs slides slides/_build/revealjs
#   then open slides/_build/revealjs/index.html in the browser
#
# You do not need to edit this file: your details are in docs/project.py.
# The PDF of the slides is made by GitHub Actions (DeckTape).

import pathlib
import sys

SLIDES = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(SLIDES.parent / "docs"))
from project import *  # noqa: E402,F401,F403

project = work_title
author = author_name
copyright = f"{academic_year}, {author_name}"
version = release = git_version

extensions = ["sphinx_revealjs"]
exclude_patterns = ["_build"]
templates_path = ["_templates"]

if show_instructions:
    tags.add("instructions")  # noqa: F821  (Sphinx defines "tags")

rst_prolog = RST_PROLOG
rst_epilog = rst_substitutions()

# --- reveal.js ---------------------------------------------------------------
revealjs_style_theme = "white"
revealjs_static_path = ["_static"]
revealjs_css_files = ["slides.css"]
revealjs_script_conf = {
    "width": 1280,          # 16:9
    "height": 720,
    "center": False,
    "hash": True,
    "slideNumber": "c/t",
    "transition": "none",
}
revealjs_script_plugins = [
    {"name": "RevealNotes", "src": "revealjs/plugin/notes/notes.js"},  # speaker notes: key S
    {"name": "RevealHighlight", "src": "revealjs/plugin/highlight/highlight.js"},  # code colours
]

# Footer of every slide (templates/page.html)
html_context = {
    "slide_footer_left": author_name,
    "slide_footer_right": f"version {git_version}",
}
