#!/usr/bin/env python2
# NOTE: This code is NOT in the PDF/photos. It is written in the same
#   style as the LED blink code (Adafruit_MCP230xx library).
# CONNECTIONS:
#   No external wiring. The LED and the buzzer are both ON BOARD the
#   ETS-IoT Kit, driven through the MCP23017 expander (I2C address 0x20).
#   LED    -> pin 0
#   BUZZER -> pin 11
#      (pin 11 = buzzer, taken from the kit manual - see code 8)

import time
import sys
sys.path.append('/home/pi/Adafruit-Raspberry-Pi-Python-Code-legacy/Adafruit_MCP230xx')
from Adafruit_MCP230xx import Adafruit_MCP230XX

LED_PIN=0
BUZZER_PIN=11

mcp=Adafruit_MCP230XX(busnum=1,address=0x20,num_gpios=16)
mcp.config(LED_PIN,mcp.OUTPUT)
mcp.config(BUZZER_PIN,mcp.OUTPUT)
mcp.output(LED_PIN,0)
mcp.output(BUZZER_PIN,0)

c=0
while True:
    mcp.output(LED_PIN,1)
    mcp.output(BUZZER_PIN,1)
    print "LED and Buzzer ON"
    time.sleep(1)
    mcp.output(LED_PIN,0)
    mcp.output(BUZZER_PIN,0)
    print "LED and Buzzer OFF"
    time.sleep(1)
    c=c+1
    if c==5:
        break
