#!/usr/bin/env python2
# CONNECTIONS (Pin mapping):
#   ETS-IoT Kit      SENSOR (HC-SR04)
#   5V        --->   VCC
#   RPi16     --->   TRIG
#   RPi18     --->   ECHO
#   GND       --->   GND

import sys
import time
import RPi.GPIO as GPIO
GPIO.setwarnings(False)
GPIO.setmode(GPIO.BOARD)
GPIO_TRIGGER = 16
GPIO_ECHO = 18
GPIO.setup(GPIO_TRIGGER,GPIO.OUT)
GPIO.setup(GPIO_ECHO,GPIO.IN)
GPIO.output(GPIO_TRIGGER,False)
time.sleep(0.5)
while True:
    GPIO.output(GPIO_TRIGGER,True)
    time.sleep(0.00001)
    GPIO.output(GPIO_TRIGGER,False)
    while GPIO.input(GPIO_ECHO)== 0:
        start = time.time()
    while GPIO.input(GPIO_ECHO)== 1:
        stop = time.time()
    elapsed = stop-start
    distance = elapsed*34300
    distance= distance/2
    print "Distance:%.1f" %distance
