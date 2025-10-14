import os
import sys

sys.path.insert(0, os.path.abspath('..'))

project = 'Project Management System API'
copyright = '2024'
author = 'Development Team'

extensions = [
    'sphinx.ext.autodoc',
    'sphinx.ext.napoleon',
    'sphinx.ext.viewcode',
]

html_theme = 'sphinx_rtd_theme'

autodoc_default_options = {
    'members': True,
    'undoc-members': True,
    'show-inheritance': True,
}
