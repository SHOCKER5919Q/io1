#!/usr/bin/env python3
# CONNECTIONS:
#   No wiring. Internet needed. Subscribes to iot/topic26 on
#   test.mosquitto.org, port 1883. Run this first, then run publisher.py.

import paho.mqtt.client as mqtt
def on_connect(client,userdata,flags,rc):
        print("connected with mqtt server"+str(rc))
        client.subscribe("iot/topic26")
def on_message(client,userdata,msg):
        print(msg.topic+" "+str(msg.payload))
client = mqtt.Client()
client.on_connect=on_connect
client.on_message=on_message
client.connect("test.mosquitto.org",1883,60)
client.loop_forever()
