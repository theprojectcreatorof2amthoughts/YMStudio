GYXX ?= gy++
GYXXFLAGS ?= --xx-warn-all --xx-warn-extra -O2
TARGET := ymstudio.lef
MODULES := $(wildcard msc/*.hlypp) $(wildcard msc/*.yaq)

.PHONY: all clean rebuild

all: $(TARGET)

$(TARGET): main.ycpp $(MODULES)
	$(GYXX) $(GYXXFLAGS) -o $(TARGET) main.ycpp

rebuild: clean all

clean:
	rm -f $(TARGET) $(TARGET).gypp.c
