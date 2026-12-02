#!/usr/bin/env bash
# CONNECTIONS:
#   No wiring. Two Raspberry Pis paired over Bluetooth.
#   Step 1: run these in the LX-Terminal on both Raspberry Pis:
#   After "scan on" it shows the nearby Bluetooth devices. Pair them,
#   then run SERVER (LL.py) on one Pi and CLIENT (CLIENT.py) on the other.

# Same commands as in the txt, sent to bluetoothctl (first command) (scan runs 20 s):
{
  echo "power on"
  sleep 1
  echo "agent on"
  sleep 1
  echo "default-agent"
  sleep 1
  echo "discoverable on"
  sleep 1
  echo "scan on"
  sleep 1
  sleep 20
} | bluetoothctl
