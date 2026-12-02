#!/usr/bin/env python2
# CONNECTIONS (Fig : MCP23017 connection with Raspberry Pi):
#   RPi3 SDA  --->  MCP23017 SDA
#   RPi3 SCL  --->  MCP23017 SCL
#   MCP23017 (I2C ADDRESS=20):
#     pin 9   = push button 1 (input with pull-up)
#     pin 10  = push button 2 (input with pull-up)
#     pins 0-8 = LEDs (outputs) - pin 0 and pin 4 are used
#   All of this is ON BOARD the ETS-IoT Kit - no external wiring.
#   Button on pin 9 pressed -> LED 0 ON, button on pin 10 pressed -> LED 4 ON,
#   no button pressed -> both LEDs OFF.

import sys
sys.path.append('/home/pi/Adafruit-Raspberry-Pi-Python-Code-legacy/Adafruit_MCP230xx')

# FIX: the manual prints 'from Adafruit_MCP230XX import ...' but the library
#      file is Adafruit_MCP230xx.py (small xx) - Linux is case-sensitive.
from Adafruit_MCP230xx import Adafruit_MCP230XX
import time

mcp = Adafruit_MCP230XX(busnum = 1, address = 0x20, num_gpios = 16) # MCP23017

# Set pin 3 to input with the pullup resistor enabled
mcp.config(9, mcp.INPUT)
mcp.pullup(9, 1)
mcp.config(10, mcp.INPUT)
mcp.pullup(10, 1)
mcp.config(0, mcp.OUTPUT)
mcp.config(1, mcp.OUTPUT)
mcp.config(2, mcp.OUTPUT)
mcp.config(3, mcp.OUTPUT)
mcp.config(4, mcp.OUTPUT)
mcp.config(5, mcp.OUTPUT)
mcp.config(6, mcp.OUTPUT)
mcp.config(7, mcp.OUTPUT)
mcp.config(8, mcp.OUTPUT)


while (True):
    print "Pin 9 = %d" % (mcp.input(9))
    print "Pin 10 = %d" % (mcp.input(10))
    pin9=mcp.input(9)
    pin10=mcp.input(10)
    #time.sleep(2)
    if (pin9==0):
        mcp.output(0,1)
    elif (pin10==0):
        mcp.output(4,1)
    else:
        mcp.output(0,0)
        mcp.output(4,0)
