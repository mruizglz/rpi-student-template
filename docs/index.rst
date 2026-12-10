|work-title|
============

.. The title, your name, group and repository are set in docs/project.py.

.. only:: instructions

   .. admonition:: Instructions
      :class: instructions

      This document has two parts:

      * the **report** of your work (chapters 1 to 7), that you write at the end
        of the course;
      * the **lab log**, that you write **in every session**, from the first day.

      Your details go in ``docs/project.py`` (section *YOUR DETAILS*); the text goes
      in the ``.rst`` files of ``docs/``. Text in red, such as :todo:`this`, is
      still to be written. Before you submit, set ``show_instructions = False``
      in ``docs/project.py``: the instruction boxes disappear.

| **Author:** |author|
| **Repository:** |repository|
| **Version:** |git-version| (|git-date|)

.. toctree::
   :maxdepth: 2
   :numbered:
   :caption: Report

   report/00-abstract
   report/01-introduction
   report/02-system
   report/03-labs
   report/04-application
   report/05-results
   report/06-problems
   report/07-conclusions
   report/references

.. toctree::
   :maxdepth: 2
   :caption: Lab log

   lablog

.. toctree::
   :maxdepth: 2
   :caption: Appendix

   traceability

.. only:: builder_html

   .. rubric:: Code documentation

   `Documentation of the code (Doxygen) <code/index.html>`_, built from the
   ``/** ... */`` comments of ``src/``. Doxygen's warnings, such as functions
   without a comment, are in ``docs/_build/doxygen/warnings.txt``.
