# Configuration file for the Sphinx documentation builder.
# https://www.sphinx-doc.org/en/master/usage/configuration.html

# -- Project information -----------------------------------------------------
project = 'GIS Staff Onboarding'
copyright = '2025, Ankney GIS'
author = 'Ankney GIS'
release = '1.0'

# -- General configuration ---------------------------------------------------
extensions = [
    "myst_parser",  # enable Markdown support
]

templates_path = ['_templates']
exclude_patterns = []

# -- Options for HTML output -------------------------------------------------
html_theme = 'alabaster'
html_static_path = ['_static']

# Optional: add custom JS (for interactive checkboxes, etc.)
def setup(app):
    app.add_js_file("custom.js")

