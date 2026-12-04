#!/usr/bin/env python3
import serial
import sys

port = '/dev/cu.usbmodem11201'  # замените на ваш порт
baud = 115200

with serial.Serial(port, baud, timeout=1) as ser:
    while True:
        try:
            line = ser.readline().decode('utf-8', errors='ignore')
            if 'dali' in line.lower() or 'bus' in line.lower():
                if 'vfs_calls' not in line:
                    print(line, end='')
        except KeyboardInterrupt:
            break
