#!/usr/bin/env python2
# CONNECTIONS:
#   No wiring. bd_addr = Bluetooth MAC address of the SERVER Pi
#   (change it to your server Pi's address).

import bluetooth
bd_addr="B8:27:EB:D3:80:2E"
port=1
sock=bluetooth.BluetoothSocket(bluetooth.RFCOMM)
sock.connect((bd_addr,port))

for i in range(5):
    text=raw_input('Enter a message:')
    sock.send(text)
sock.close()
