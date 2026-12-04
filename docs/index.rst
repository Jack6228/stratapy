.. title:: Home

.. raw:: html

   <section class="hero-section" style="margin-bottom: 2rem;">
      <div class="hero-glow" aria-hidden="true">
         <div class="hero-glow-amber"></div>
      </div>

      <div class="hero-container">
         <h1 class="hero-title">
            <span class="hero-text-gradient-anim">stratapy</span> Docs
         </h1>

         <p class="hero-subtitle">
            A Python package for producing high-quality, publication-ready stratigraphic logs from simple input files.
         </p>

         <div class="hero-features">
         <div class="hero-feature-item">
               <span class="material-symbols-outlined hero-feature-icon" style="margin-top: 0.1rem;">terminal</span>
               <span>pip install stratapy</span>
            </div>
         </div>
      </div>

      <br><br>

   </section>

stratapy is a Python package which enables quick generation and easy visualisation of sedimentary logs (i.e. cores or stratigraphic sections) using stratigraphic data across multiple disciplines. It uses simple excel/csv/txt input files to plot stratigraphic columns, ideal for non-programmers. This package enables geoscientists to efficiently document, analyse, and interpret geological layers at both macro- and micro-scales for research purposes.

The buttons below will take you to the main sections of the documentation, including a quick tutorial to get you started, a customisation guide to show you how to adjust any aspect of your logs, and a reference section with examples for inspiration.

.. grid:: 1 1 3 3
   :gutter: 3

   .. grid-item-card:: What is stratapy?
      :link: getting_started/what_is_stratapy
      :link-type: doc
      :class-card: nav-card blob-hover arrow-action

      Learn what stratapy can do and how it works

   .. grid-item-card:: Installation
      :link: getting_started/installation/index
      :link-type: doc
      :class-card: nav-card blob-hover arrow-action

      Install stratapy from scratch

   .. grid-item-card:: Tutorial
      :link: getting_started/tutorial/index
      :link-type: doc
      :class-card: nav-card blob-hover arrow-action

      From zero to your first figure

   .. grid-item-card:: Customisation How-to's
      :link: customisation/customisation_options
      :link-type: doc
      :class-card: nav-card blob-hover arrow-action

      How to customise any aspect of a log

   .. grid-item-card:: Gallery
      :link: reference/gallery
      :link-type: doc
      :class-card: nav-card blob-hover arrow-action

      See examples & get inspiration

   .. grid-item-card:: API Reference
      :link: reference/api_reference/index
      :link-type: doc
      :class-card: nav-card blob-hover arrow-action

      Full details of all functions

----

.. tip::
   The documentation is complimented with a Jupyter Notebook, which includes interactive versions of the examples and tutorials. You can `download the notebook here <https://github.com/Jack6228/stratapy/blob/main/examples/Tutorial.ipynb>`_, or `use it online through Google Colab <https://colab.research.google.com/github/Jack6228/stratapy/blob/main/examples/Tutorial.ipynb>`_ (more details about Colab :doc:`here <getting_started/installation/online_platforms>`).

Citing stratapy
---------------

If you use stratapy in your research, to create figures, or for any other purpose, please cite the following publication:

.. epigraph::

   Smith, J.L., Antoniou, C. & Alexander, R. Stratapy: a tool for automated stratigraphic log visualisation. Sci Rep 16, 28256 (2026). https://doi.org/10.1038/s41598-026-58501-2

.. code-block:: none

   @article{smith2026stratapy,
      title={Stratapy: a tool for automated stratigraphic log visualisation},
      author={Smith, Jack Lee and Antoniou, Christina and Alexander, Ruaridh},
      journal={Scientific Reports},
      year={2026},
      volume={16},
      issue={28256},
      month={June},
      publisher={Nature Publishing Group},
      doi={10.1038/s41598-026-58501-2},
      url={https://www.nature.com/articles/s41598-026-58501-2}
   }

|PyPI| |Docs| |Colab|

.. |PyPI| image:: https://img.shields.io/badge/PyPI-stratapy-FCB001?logo=pypi
   :target: https://pypi.org/project/stratapy/

.. |Docs| image:: https://img.shields.io/badge/ReadTheDocs-latest-8ca1af?logo=readthedocs
   :target: https://stratapy.readthedocs.io/en/latest/?badge=latest

.. |Colab| image:: https://colab.research.google.com/assets/colab-badge.svg
   :target: https://colab.research.google.com/github/Jack6228/stratapy/blob/main/examples/ManuscriptFigures.ipynb

.. image:: https://zenodo.org/badge/DOI/10.1038/s41598-026-58501-2.svg
   :alt: DOI badge
   :target: https://doi.org/10.1038/s41598-026-58501-2

.. Table of Contents:
.. ------------------

.. toctree::
   :maxdepth: 2
   :hidden:
   :caption: GETTING STARTED

   getting_started/what_is_stratapy
   getting_started/installation/index
   getting_started/tutorial/index

.. toctree::
   :maxdepth: 2
   :hidden:
   :caption: CUSTOMISATION GUIDE

   customisation/customisation_options
   customisation/legend
   customisation/labels
   customisation/grain_size/index
   customisation/figure_layout
   customisation/additional_elements/index
   customisation/advanced_plotting/index
   customisation/adjusting_assets/index

.. toctree::
   :maxdepth: 2
   :hidden:
   :caption: REFERENCE

   reference/gallery
   reference/available_assets
   reference/grainsize_reference
   reference/api_reference/index
   reference/changelog

.. Indices and tables
.. ==================

.. * :ref:`genindex`
.. * :ref:`modindex`
.. * :ref:`search`