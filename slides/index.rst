.. Your presentation: about 10 slides for 10 minutes, one idea per slide.
   Every "Title" underlined with ----- is a new slide.
   Your details (title, name, group, repository) are in docs/project.py.
   Speaker notes (.. revealjs-notes::) are seen only in the speaker view (key S).

|work-title|
============

.. container:: title-slide

   .. container:: subtitle

      |work-subtitle|

   .. container:: author

      |author-name|

   |group-year|

   .. container:: small

      |course|

      |repository| · version |git-version|

Goal
----

.. only:: instructions

   .. admonition:: Instructions
      :class: instructions

      One sentence with the goal and, at most, three points. This is the slide
      the examiners will remember: say what you built.

* :todo:`which system you built`
* :todo:`what the application does`
* :todo:`what you demonstrated`

Architecture
------------

.. only:: instructions

   .. admonition:: Instructions
      :class: instructions

      You can use a course diagram (``docs/figures/course/``). Explain each box
      out loud; do not read the slide.

.. image:: ../docs/figures/course/00-overview-host-target.svg
   :height: 420px
   :align: center

.. revealjs-notes::

   The PC builds the system; the Raspberry Pi runs it. Three links: microSD card,
   serial cable and network.

How the system is built
-----------------------

.. container:: columns

   .. container:: column

      .. only:: instructions

         .. admonition:: Instructions
            :class: instructions

            The key decisions in your configuration, and why.

      * Buildroot 2025.02.20 (LTS), pinned as a submodule
      * :todo:`decision 1`
      * :todo:`decision 2`

   .. container:: column

      .. image:: ../docs/figures/course/04-buildroot-pipeline.svg
         :height: 400px

The application
---------------

.. only:: instructions

   .. admonition:: Instructions
      :class: instructions

      The most interesting piece of code, not the whole program.

.. code-block:: c

   int fd = open("/dev/i2c-1", O_RDWR);
   /* replace with your code */

:todo:`what it does and why it is written this way`

Results
-------

.. only:: instructions

   .. admonition:: Instructions
      :class: instructions

      Real data: a plot, a table or a photo of the working system. Always give the units.
      Your images go in ``docs/figures/own/``.

.. container:: columns

   .. container:: column

      .. image:: ../docs/figures/own/placeholder.svg
         :height: 300px

   .. container:: column

      * :todo:`result 1`
      * :todo:`result 2`

Demonstration
-------------

.. only:: instructions

   .. admonition:: Instructions
      :class: instructions

      If you give a live demo, keep this slide with screenshots as a plan B.

.. image:: ../docs/figures/own/placeholder.svg
   :height: 400px
   :align: center

Problems and how I solved them
------------------------------

.. only:: instructions

   .. admonition:: Instructions
      :class: instructions

      Two problems at most, with symptom, cause and solution.

.. admonition:: Problem 1: :todo:`symptom`

   :todo:`cause and solution`

.. admonition:: Problem 2: :todo:`symptom`

   :todo:`cause and solution`

Conclusions
-----------

* :todo:`goal met / not met`
* :todo:`what I would improve`
* :todo:`what I learned`

Traceability
------------

Everything presented is in |repository|.

.. list-table::
   :widths: 35 65

   * - Version of these slides
     - |git-version|
   * - Lab 5
     - |tag-lab5|
   * - Lab 6
     - |tag-lab6|

.. container:: title-slide

   **Questions?**
