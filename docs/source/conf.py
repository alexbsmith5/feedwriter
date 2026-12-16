# Configuration file for the Sphinx documentation builder.
#
# For the full list of built-in configuration values, see the documentation:
# https://www.sphinx-doc.org/en/master/usage/configuration.html

# -- General configuration ---------------------------------------------------
# https://www.sphinx-doc.org/en/master/usage/configuration.html#general-configuration

extensions = [
    "sphinx_markdown_builder",
    "sphinx.ext.autodoc",
]

# sphinx_markdown_builder
markdown_anchor_signatures = True
markdown_anchor_sections = True
markdown_flavor = "github"
markdown_http_base = "."
markdown_uri_doc_suffix = ""

autodoc_member_order = "bysource"
autoclass_content = "init"

root_doc = "_Sidebar"

# -- Options for HTML output -------------------------------------------------
# https://www.sphinx-doc.org/en/master/usage/configuration.html#options-for-html-output

html_theme = "alabaster"
html_static_path = ["_static"]
