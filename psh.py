#!/usr/bin/env python2
# NOTE: This code is NOT in the PDF/photos. It is written in the same
#   style as the LED blink code (Adafruit_MCP230xx library).
# CONNECTIONS:
#   No external wiring. The push button and the LED are both ON BOARD
#   the ETS-IoT Kit.
#   LED    -> MCP23017 expander, I2C address 0x20, pin 0 (same as LED blink code)
#   BUTTON -> MCP23017 expander, I2C address 0x20, pin 10
#      (pin 10 = button, taken from the kit manual - see code 8)
#   Button uses pull-up, so: pressed = 0, released = 1.

import time
import sys
sys.path.append('/home/pi/Adafruit-Raspberry-Pi-Python-Code-legacy/Adafruit_MCP230xx')
from Adafruit_MCP230xx import Adafruit_MCP230XX

LED_PIN=0
BUTTON_PIN=10

mcp=Adafruit_MCP230XX(busnum=1,address=0x20,num_gpios=16)

mcp.config(LED_PIN,mcp.OUTPUT)
mcp.output(LED_PIN,0)
mcp.config(BUTTON_PIN,mcp.INPUT)
mcp.pullup(BUTTON_PIN,1)

while True:
    b=mcp.input(BUTTON_PIN)
    if b==0:
        mcp.output(LED_PIN,1)
        print "Button Pressed - LED ON"
    else:
        mcp.output(LED_PIN,0)
        print "Button Released - LED OFF"
    time.sleep(0.2)
