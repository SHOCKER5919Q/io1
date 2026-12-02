#!/usr/bin/env python2
# CONNECTIONS (Fig : MCP23017 connection with Raspberry Pi):
#   RPi3 SDA  --->  MCP23017 SDA
#   RPi3 SCL  --->  MCP23017 SCL
#   MCP23017 (I2C ADDRESS=20) pin 11  --->  BUZZER
#   MCP23017 pin 10 = on-board push button (input with pull-up)
#   All of this is ON BOARD the ETS-IoT Kit - no external wiring.
#   Button pressed (pin10 = 0) -> buzzer ON, released -> buzzer OFF.

import sys
sys.path.append('/home/pi/Adafruit-Raspberry-Pi-Python-Code-legacy/Adafruit_MCP230xx')

# FIX: the manual prints 'from Adafruit_MCP230XX import ...' but the library
#      file is Adafruit_MCP230xx.py (small xx) - Linux is case-sensitive.
from Adafruit_MCP230xx import Adafruit_MCP230XX
import time

mcp = Adafruit_MCP230XX(busnum = 1, address = 0x20, num_gpios = 16) # MCP23017

# Set pin 3 to input with the pullup resistor enabled
mcp.config(10, mcp.INPUT)
mcp.pullup(10, 1)
mcp.config(11, mcp.OUTPUT)


while (True):
    print "Pin 10 = %d" % (mcp.input(10))
    pin10=mcp.input(10)
    #time.sleep(2)
    if (pin10==0):
        mcp.output(11,1)
    else:
        mcp.output(11,0)
