#!/usr/bin/env python3
# CONNECTIONS:
#   Zigbee (end device) module plugged into the COMPUTER by USB.
#   Windows port = COM12 (check your port number in Device Manager).
#   On the Raspberry Pi kit the port is /dev/ttyUSB0 (the block inside
#   the ''' quotes below is the Pi version, it is commented out).
#   Baud rate 9600. Text typed here appears on the Coordinator.

import time
import serial

'''
ser=serial.Serial(port='/dev/ttyUSB0',
                  baudrate=9600,
                  parity=serial.PARITY_NONE,
                  stopbits=serial.STOPBITS_ONE,
                  bytesize=serial.EIGHTBITS,
                  timeout=1)
'''
ser=serial.Serial(port='COM12',
                  baudrate=9600,
                  timeout=1)
while True:
    msg=input('Enter text to send to coordinator')
    ser.write(msg.encode())
    time.sleep(1)
