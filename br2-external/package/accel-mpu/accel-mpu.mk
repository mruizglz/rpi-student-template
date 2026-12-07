################################################################################
#
# accel-mpu
#
# Lab 5: the Lab 1 program built and installed by Buildroot.
# The source is not downloaded: it is taken from src/accel-mpu/ in this
# repository (SITE_METHOD = local), so every change you commit is built.
#
################################################################################

ACCEL_MPU_VERSION = 1.0
ACCEL_MPU_SITE = $(BR2_EXTERNAL_UPM_RPI_PATH)/../src/accel-mpu
ACCEL_MPU_SITE_METHOD = local
ACCEL_MPU_LICENSE = MIT

define ACCEL_MPU_BUILD_CMDS
	$(TARGET_MAKE_ENV) $(MAKE) -C $(@D) \
		CC="$(TARGET_CC)" CFLAGS="$(TARGET_CFLAGS)" LDFLAGS="$(TARGET_LDFLAGS)"
endef

define ACCEL_MPU_INSTALL_TARGET_CMDS
	$(TARGET_MAKE_ENV) $(MAKE) -C $(@D) DESTDIR=$(TARGET_DIR) install
endef

$(eval $(generic-package))
