.. _sec-traceability:

Traceability
============

This appendix is filled in automatically from the repository: do not edit it.

Version of this document
------------------------

.. list-table:: Version of this document.
   :name: tab-version
   :widths: 35 65

   * - Repository
     - |repository|
   * - Version (``git describe``)
     - |git-version|
   * - Commit date
     - |git-date|

If the version ends in ``-dirty``, the PDF was built with uncommitted changes and
does not match any commit.

Lab tags
--------

.. include:: _generated/tags.rst

Buildroot configuration
-----------------------

.. literalinclude:: ../br2-external/configs/upm_rpi4_defconfig
   :caption: br2-external/configs/upm_rpi4_defconfig in this version.
   :name: lst-defconfig

.. literalinclude:: ../br2-external/board/upm-rpi4/linux.fragment
   :caption: Kernel configuration fragment (br2-external/board/upm-rpi4/linux.fragment).
   :name: lst-linux-fragment
