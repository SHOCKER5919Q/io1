#!/usr/bin/env python3
# CONNECTIONS:
#   No wiring diagram in the photos. BME280 is on the ETS-IoT Kit and
#   connects over I2C (SDA / SCL). The library is in
#   /home/pi/ETS_IoT KIT demo/DemoCode/BME280

path= '/home/pi/ETS_IoT KIT demo/DemoCode/BME280'
import time
import sys
sys.path.append(path)
import BME280lib as bme
c=0

while True:
    t,p,h = bme.readBME280All()
    print ('temparature: ',t)
    print( 'pressure: ',p)
    print ('humidity: ',h)
    time.sleep(2)
    c=c+1
    if c==3:

        break
