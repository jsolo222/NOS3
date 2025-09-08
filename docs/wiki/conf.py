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

latex_elements = {
    'preamble': r'''
    \usepackage{titling}
    \usepackage{graphicx}

    % Title formatting
    \pretitle{%
      \begin{center}
      \includegraphics[width=0.5\textwidth]{_static/jstar_nos3.png}\\[2em]
      \fontsize{40}{48}\selectfont\bfseries
    }
    \posttitle{\par\end{center}\vskip 2em}

    % Author
    \preauthor{\begin{center}\fontsize{24}{28}\selectfont}
    \postauthor{\par\end{center}\vskip 1em}

    % Date
    \predate{\begin{center}\fontsize{20}{24}\selectfont\itshape}
    \postdate{\par\end{center}\vskip 2em}
    ''',
}

latex_documents = [
    ('index', 'nos3.tex', 'NOS3 Documentation', 'NASA-JSTAR', 'manual'),
]
