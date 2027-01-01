# Configuration file for the Sphinx documentation builder.
#
# For the full list of built-in configuration values, see the documentation:
# https://www.sphinx-doc.org/en/master/usage/configuration.html

project = "feedwriter"
copyright = "2027, Alex Smith. Licensed under LGPL-3.0."
author = "Alex Smith"

# -- General configuration ---------------------------------------------------
# https://www.sphinx-doc.org/en/master/usage/configuration.html#general-configuration

extensions = [
    "sphinx.ext.autodoc",
    "myst_parser",
]

# furo
html_title = "feedwriter"
root_doc = "index"
html_theme_options = {
    "source_repository": "https://github.com/alexbsmith5/feedwriter/",
    "source_branch": "main",
    "source_directory": "docs/source/",
}

autodoc_member_order = "bysource"
autodoc_typehints = "description"
autoclass_content = "init"

# -- Options for HTML output -------------------------------------------------
# https://www.sphinx-doc.org/en/master/usage/configuration.html#options-for-html-output

html_theme = "furo"
html_static_path = ["_static"]
