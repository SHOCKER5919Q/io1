#!/usr/bin/env python2
# CONNECTIONS:
#   BME280 on the kit (I2C). The Pi must be connected to the Internet.
#   Broker: test.mosquitto.org   Topic: iot/topic26

import sys
import paho.mqtt.publish as publish
sys.path.append("/home/pi/ETS_IoT KIT demo/DemoCode/BME280")
import BME280lib as b
t,p,h=b.readBME280All()
publish.single("iot/topic26","BME Sensor data(t,p,h) %s %s %s" %(t,p,h),hostname="test.mosquitto.org")
print("done")
