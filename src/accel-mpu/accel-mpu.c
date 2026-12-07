/*
 * accel-mpu: show the 3-axis acceleration of an MPU-6000/6050 every 3 s.
 * Lab 1. Complete the parts marked TODO using the sensor's register map.
 *
 * Build on the Raspberry Pi with "make"; see the Makefile for other options.
 */
#include <errno.h>
#include <fcntl.h>
#include <linux/i2c-dev.h>
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <sys/ioctl.h>
#include <unistd.h>

#define I2C_BUS   "/dev/i2c-1"  /* I2C bus on the 40-pin header */
#define MPU_ADDR  0x68          /* sensor address; check it with i2cdetect -y 1 */
#define PERIOD_S  3

int main(void)
{
	int fd = open(I2C_BUS, O_RDWR);
	if (fd < 0) {
		fprintf(stderr, "open %s: %s\n", I2C_BUS, strerror(errno));
		return EXIT_FAILURE;
	}
	if (ioctl(fd, I2C_SLAVE, MPU_ADDR) < 0) {
		fprintf(stderr, "I2C address 0x%02x: %s\n", MPU_ADDR, strerror(errno));
		close(fd);
		return EXIT_FAILURE;
	}

	/* TODO: wake the sensor up (it starts in sleep mode). */

	for (;;) {
		int16_t ax = 0, ay = 0, az = 0;

		/* TODO: read the six acceleration registers and build ax, ay, az. */
		/* TODO: convert to g using the sensitivity of the selected range. */

		printf("ax=%6d ay=%6d az=%6d\n", ax, ay, az);
		fflush(stdout);
		sleep(PERIOD_S);
	}
	/* Improvement: stop cleanly on Ctrl-C and close the bus. */
}
