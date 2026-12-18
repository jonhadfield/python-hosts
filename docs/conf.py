"""Sphinx configuration for python-hosts documentation."""

import os
import sys

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

# Keep in sync with setup.py
release = '2.0.1'
version = '2.0'

# -- Project information -----------------------------------------------------

project = 'python-hosts'
copyright = '2015–2026, Jon Hadfield'
author = 'Jon Hadfield'

# -- General configuration ---------------------------------------------------

extensions = [
    'sphinx.ext.autodoc',
    'sphinx.ext.autosummary',
    'sphinx.ext.intersphinx',
    'sphinx.ext.napoleon',
    'sphinx.ext.viewcode',
    'sphinx_copybutton',
]

templates_path = ['_templates']
exclude_patterns = ['_build', 'Thumbs.db', '.DS_Store']

language = 'en'
master_doc = 'index'
source_suffix = '.rst'

napoleon_google_docstring = True
napoleon_numpy_docstring = True
napoleon_include_init_with_doc = True
napoleon_use_param = True
napoleon_use_rtype = True

autosummary_generate = True
autodoc_member_order = 'bysource'
autodoc_typehints = 'description'
autodoc_default_options = {
    'members': True,
    'undoc-members': False,
    'show-inheritance': True,
}

intersphinx_mapping = {
    'python': ('https://docs.python.org/3', None),
}

copybutton_prompt_text = r'>>> |\.\.\. |\$ '
copybutton_prompt_is_regexp = True

# -- HTML output -------------------------------------------------------------

html_theme = 'furo'
html_title = f'python-hosts {release}'
html_short_title = 'python-hosts'
html_static_path = ['_static']
html_css_files = ['custom.css']
html_show_sourcelink = False
html_show_sphinx = False
html_copy_source = False

html_theme_options = {
    'sidebar_hide_name': False,
    'navigation_with_keys': True,
    'source_repository': 'https://github.com/jonhadfield/python-hosts/',
    'source_branch': 'devel',
    'source_directory': 'docs/',
    'footer_icons': [
        {
            'name': 'GitHub',
            'url': 'https://github.com/jonhadfield/python-hosts',
            'html': (
                '<svg stroke="currentColor" fill="currentColor" stroke-width="0" '
                'viewBox="0 0 16 16" height="1.2em" width="1.2em">'
                '<path fill-rule="evenodd" d="M8 0C3.58 0 0 3.58 0 8c0 3.54 '
                '2.29 6.53 5.47 7.59.4.07.55-.17.55-.38 0-.19-.01-.82-.01-1.49'
                '-2.01.37-2.53-.49-2.69-.94-.09-.23-.48-.94-.82-1.13-.28-.15'
                '-.68-.52-.01-.53.63-.01 1.08.58 1.23.82.72 1.21 1.87.87 '
                '2.33.66.07-.52.28-.87.51-1.07-1.78-.2-3.64-.89-3.64-3.95 '
                '0-.87.31-1.59.82-2.15-.08-.2-.36-1.02.08-2.12 0 0 .67-.21 '
                '2.2.82.64-.18 1.32-.27 2-.27.68 0 1.36.09 2 .27 1.53-1.04 '
                '2.2-.82 2.2-.82.44 1.1.16 1.92.08 2.12.51.56.82 1.27.82 2.15 '
                '0 3.07-1.87 3.75-3.65 3.95.29.25.54.73.54 1.48 0 1.07-.01 '
                '1.93-.01 2.2 0 .21.15.46.55.38A8.013 8.013 0 0016 8c0-4.42'
                '-3.58-8-8-8z"></path></svg>'
            ),
            'class': '',
        },
    ],
    'light_css_variables': {
        'color-brand-primary': '#0369a1',
        'color-brand-content': '#0369a1',
        'font-stack': (
            '"IBM Plex Sans", "Segoe UI", system-ui, -apple-system, sans-serif'
        ),
        'font-stack--monospace': (
            '"IBM Plex Mono", "SF Mono", ui-monospace, Menlo, Consolas, monospace'
        ),
    },
    'dark_css_variables': {
        'color-brand-primary': '#38bdf8',
        'color-brand-content': '#7dd3fc',
        'font-stack': (
            '"IBM Plex Sans", "Segoe UI", system-ui, -apple-system, sans-serif'
        ),
        'font-stack--monospace': (
            '"IBM Plex Mono", "SF Mono", ui-monospace, Menlo, Consolas, monospace'
        ),
    },
}

pygments_style = 'default'
pygments_dark_style = 'monokai'

# -- Other builders ----------------------------------------------------------

htmlhelp_basename = 'python_hostsdoc'

latex_documents = [
    (master_doc, 'python_hosts.tex', 'python-hosts Documentation',
     'Jon Hadfield', 'manual'),
]

man_pages = [
    (master_doc, 'python-hosts', 'python-hosts Documentation', [author], 1),
]

texinfo_documents = [
    (
        master_doc,
        'python_hosts',
        'python-hosts Documentation',
        author,
        'python_hosts',
        'A Python library for managing hosts files on Unix and Windows.',
        'Miscellaneous',
    ),
]

epub_title = project
epub_author = author
epub_publisher = author
epub_copyright = copyright
epub_exclude_files = ['search.html']
