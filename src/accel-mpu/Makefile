# accel-mpu: Lab 1 program.
#   On the Raspberry Pi:   make
#   Cross-compiling:       make CC=../../output/host/bin/aarch64-linux-gcc
#   From Buildroot (Lab 5) CC, CFLAGS and LDFLAGS come from the package .mk
CC      ?= gcc
CFLAGS  ?= -O2 -g
CFLAGS  += -Wall -Wextra
LDLIBS  += -lm
PREFIX  ?= /usr

BIN = accel-mpu
SRC = accel-mpu.c

$(BIN): $(SRC)
	$(CC) $(CFLAGS) $(LDFLAGS) -o $@ $^ $(LDLIBS)

install: $(BIN)
	install -D -m 0755 $(BIN) $(DESTDIR)$(PREFIX)/bin/$(BIN)

clean:
	rm -f $(BIN) *.o

.PHONY: install clean
