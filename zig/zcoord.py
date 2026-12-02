#!/usr/bin/env python3
# CONNECTIONS:
#   Zigbee (coordinator) module plugged into the COMPUTER by USB.
#   Windows port = COM4 (check your port number in Device Manager).
#   On the Raspberry Pi kit the port is /dev/ttyUSB0 (the block inside
#   the ''' quotes below is the Pi version, it is commented out).
#   Baud rate 9600. Run this first, then run the End Device code.

import time
import serial

'''
s=serial.Serial( port='/dev/ttyUSB0',
                 baudrate=9600,
                 parity=serial.PARITY_NONE,
                 stopbits=serial.STOPBITS_ONE,
                 bytesize=serial.EIGHTBITS,
                 timeout=1 )
'''


s=serial.Serial( port='COM4',
                 baudrate=9600,
                 timeout=1 )


while True:
    msg=s.readline().strip()
    print("MSG",msg.decode())
    time.sleep(1)
