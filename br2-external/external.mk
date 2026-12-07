# Include the .mk file of every package in package/
include $(sort $(wildcard $(BR2_EXTERNAL_UPM_RPI_PATH)/package/*/*.mk))
