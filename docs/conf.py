# Point to the source code directory
import os, sys, datetime
sys.path.insert(0, os.path.abspath('../src'))

# -- Project information -----------------------------------------------------

year = str(datetime.datetime.now().year)
project = 'stratapy'
copyright = f'{year}, Jack Lee Smith, Christina Antoniou, Ruaridh Alexander'
author = 'Jack Lee Smith, Christina Antoniou, Ruaridh Alexander'
release = '1.0.2.dev0'

# -- General configuration ---------------------------------------------------

extensions = [
    'sphinx.ext.autodoc',  # Pulls docstrings from code
    'sphinx.ext.napoleon', # Supports Google/NumPy docstring styles
    'sphinx_design',
]

templates_path = ['_templates']
exclude_patterns = ['_build', 'Thumbs.db', '.DS_Store']

# -- Options for HTML output -------------------------------------------------

html_theme = 'sphinx_rtd_theme' # Clean, modern look
html_logo = '_static/stratapy_horizontal.png'  # Logo file
html_theme_options = {
    'logo_only': True,  # Use logo only, no text
}
html_sidebars = {
    '**': [
        'globaltoc.html',  # Global table of contents
        'relations.html',  # Next/prev links
        'searchbox.html',  # Search box
    ]
}
html_static_path = ['_static']
html_css_files = ['styles.css']
html_favicon = '_static/stratapy.ico'  # Favicon file
#html_extra_path = ['examples'] # Include CSV files in the build
