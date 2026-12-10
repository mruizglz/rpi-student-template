.. _sec-application:

Data acquisition application
============================

.. only:: instructions

   .. admonition:: Instructions
      :class: instructions

      Describe your sensor program as an engineer who has to maintain it would:
      structure, design decisions and how it is built. Include only the code
      fragments you explain in the text; the full code is in the repository
      (``src/``). You can include a file of the repository directly, for example
      ``.. literalinclude:: ../../src/accel-mpu/accel-mpu.c`` with ``:lines:``
      to choose the lines.

      The reference of every function (parameters and return values) is
      built by Doxygen from the comments of your code: link to it instead of
      copying it here, and use this chapter to explain the design.

Design
------

:todo:`program structure: sensor initialisation, read loop, conversion to physical units and output.`

Sensor access
-------------

.. code-block:: c
   :caption: Reading the acceleration registers (example to replace with your code).
   :name: lst-read

   int fd = open("/dev/i2c-1", O_RDWR);
   /* ... */

:todo:`explain` :numref:`lst-read`.

Conversion to physical units
----------------------------

:todo:`from the raw reading to m/s² or to g: sensor scale and offset correction.`
