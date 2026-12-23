import os
import sys
from datetime import date

sys.path.insert(0, os.path.abspath("../.."))

project = "codeseeker"
copyright = f"{date.today().year}, leugimkm"
author = "leugimkm"

release = "0.0.1"

extensions = [
    "sphinx.ext.autodoc",
    # 'sphinx.ext.autosummary',
    "sphinx.ext.napoleon",
    "sphinx.ext.todo",
]

autodoc_typehints = "description"
todo_include_todos = True
templates_path = ["_templates"]
exclude_patterns = []

html_theme = "alabaster"
html_theme_options = {
    "show_powered_by": False,
}
html_static_path = ["_static"]
html_show_sourcelink = False
