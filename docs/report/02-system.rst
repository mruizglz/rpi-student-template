.. _sec-system:

System description
==================

.. only:: instructions

   .. admonition:: Instructions
      :class: instructions

      Explain the architecture in your own words: what runs on the PC, what runs on
      the Raspberry Pi and how they communicate. You can reuse the course diagrams
      of ``docs/figures/course/``, but the text must be yours and refer to the
      figure, for example "as :numref:`fig-architecture` shows, ...".

.. _fig-architecture:

.. figure:: ../figures/course/00-overview-host-target.svg
   :width: 100%

   Architecture of the working environment: the PC builds the system and the
   Raspberry Pi runs it.

:todo:`explain the figure: the role of the PC, of the Raspberry Pi and of the three links (microSD card, serial cable and network).`

Hardware
--------

.. list-table:: Hardware used.
   :name: tab-hardware
   :header-rows: 1
   :widths: 35 65

   * - Item
     - Model / feature
   * - Board
     - Raspberry Pi 4 Model B (BCM2711)
   * - RAM
     - :todo:`GB`
   * - microSD card
     - :todo:`capacity and class`
   * - Sensors
     - :todo:`accelerometer and colour sensor models`
   * - Serial adapter
     - :todo:`USB-TTL cable model`

Software
--------

.. list-table:: Software versions. Copy them from your repository and your board, not from memory.
   :name: tab-software
   :header-rows: 1
   :widths: 25 30 45

   * - Component
     - Version
     - Where to check it
   * - Buildroot
     - 2025.02.20 (LTS)
     - ``git submodule status``
   * - Linux kernel
     - :todo:`version`
     - ``uname -r`` on the board
   * - Toolchain
     - :todo:`GCC version`
     - ``aarch64-linux-gcc --version``
   * - BusyBox
     - :todo:`version`
     - ``busybox`` on the board
