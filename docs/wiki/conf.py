# Configuration file for the Sphinx documentation builder.
#
# For the full list of built-in configuration values, see the documentation:
# https://www.sphinx-doc.org/en/master/usage/configuration.html

# -- Project information -----------------------------------------------------
# https://www.sphinx-doc.org/en/master/usage/configuration.html#project-information

project = 'NOS3 Documentation'
copyright = '2025, NASA-JSTAR'
author = 'NASA-JSTAR'

# -- General configuration ---------------------------------------------------
# https://www.sphinx-doc.org/en/master/usage/configuration.html#general-configuration

extensions = [
    'myst_parser',
]

source_suffix = {
    '.rst': 'restructuredtext',
    '.md': 'markdown',
}

templates_path = ['_templates']
exclude_patterns = ['_build', 'Thumbs.db', '.DS_Store']



# -- Options for HTML output -------------------------------------------------
# https://www.sphinx-doc.org/en/master/usage/configuration.html#options-for-html-output

html_theme = 'sphinx_rtd_theme'
html_theme_options = {
    "collapse_navigation": False,
    "navigation_depth": 4,
    "titles_only": False,
}

drawio_headless = False
html_use_index = False
html_static_path = ['_static']
html_css_files = ['custom.css']

# -- Options for LaTeX / PDF output ------------------------------------------
# Ensure the NOS3 logo is copied into the LaTeX build folder
# Path is relative to conf.py (assuming conf.py is in docs/wiki/)
latex_additional_files = ['_static/jstar_nos3.png']

latex_elements = {
    'preamble': r'''
\usepackage{titling}
\usepackage{graphicx}
\usepackage{geometry}
\geometry{a4paper, margin=1in}

% Title formatting
\pretitle{%
  \begin{center}
  % Use just the filename; Sphinx will copy it to LaTeX build dir
  \includegraphics[width=0.6\textwidth]{jstar_nos3.png}\\[3em]
  \fontsize{50}{60}\selectfont\bfseries
}
\posttitle{\par\end{center}\vskip 3em}

% Author formatting
\preauthor{\begin{center}\fontsize{28}{34}\selectfont}
\postauthor{\par\end{center}\vskip 2em}

% Date formatting
\predate{\begin{center}\fontsize{24}{28}\selectfont\itshape}
\postdate{\par\end{center}\vskip 3em}
''',
}

latex_documents = [
    ('index', 'nos3.tex', 'NOS3 Documentation', 'NASA-JSTAR', 'manual'),
]
