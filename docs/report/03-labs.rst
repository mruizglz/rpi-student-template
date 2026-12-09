.. _sec-labs:

Work done in each lab
=====================

.. only:: instructions

   .. admonition:: Instructions
      :class: instructions

      One section per lab, always with the same structure:

      #. **Goal**: one or two sentences.
      #. **What I did**: the important steps, not all of them. Include the key
         commands in a ``code-block`` and explain why, not only what.
      #. **Evidence**: a screenshot or photo (in ``docs/figures/own/``) or the
         output of a command that shows it works.
      #. **Traceability**: the line ``|tag-labN|`` prints the commit and the date
         of the tag by itself; do not change it.

      Console output is better copied as text in a ``code-block`` than as a
      screenshot: it is easier to read and takes less space. Your
      :doc:`lab log <../lablog>` has the details of every session.

Lab 0: shell and git
--------------------

:Goal: :todo:`goal of the lab.`
:What I did: :todo:`what you learned from the add, commit, push workflow.`
:Traceability: |tag-lab0|

Lab 1: Raspberry Pi OS and the sensors
--------------------------------------

:Goal: :todo:`goal of the lab.`
:What I did: :todo:`how you enabled the I2C bus and checked the sensors.`

.. code-block:: console
   :caption: Detecting the sensors on bus 1.
   :name: lst-i2cdetect

   $ i2cdetect -y 1
   # paste here the real output from your board

:Evidence: :todo:`explain` :numref:`lst-i2cdetect`: :todo:`at which addresses the sensors appear and why.`
:Traceability: |tag-lab1|

Lab 2: first Buildroot image
----------------------------

:Goal: :todo:`goal of the lab.`
:What I did: :todo:`starting configuration, build and writing the card.`

.. _fig-lab2-boot:

.. figure:: ../figures/own/placeholder.svg
   :width: 70%

   System boot on the serial console. :todo:`replace the image with figures/own/lab2-boot.png`

:Evidence: :todo:`describe what` :numref:`fig-lab2-boot` :todo:`shows.`
:Traceability: |tag-lab2|

Lab 3: customisation and networking
-----------------------------------

:Goal: :todo:`goal of the lab.`
:What I did: :todo:`each configuration change and its commit. Show at least one git diff of the defconfig.`

.. code-block:: diff
   :caption: A defconfig change seen with git diff.
   :name: lst-defconfig-diff

   +BR2_TARGET_GENERIC_HOSTNAME="rpi01"

:Traceability: |tag-lab3|

Lab 4: cross-compilation and debugging
--------------------------------------

:Goal: :todo:`goal of the lab.`
:What I did: :todo:`how you built, deployed and debugged with gdbserver.`

.. _fig-lab4-debugging:

.. figure:: ../figures/own/placeholder.svg
   :width: 70%

   Remote debugging session in VS Code. :todo:`replace the image with figures/own/lab4-debugging.png`

:Traceability: |tag-lab4|

Lab 5: the application as a Buildroot package
---------------------------------------------

:Goal: :todo:`goal of the lab.`
:What I did: :todo:`explain your accel-mpu.mk recipe line by line.`
:Traceability: |tag-lab5|

Lab 6: kernel configuration
---------------------------

:Goal: :todo:`goal of the lab.`
:What I did: :todo:`which kernel option you changed, why, and how you checked it was enabled.`
:Traceability: |tag-lab6|
