# simple helper if you want to send serial commands from other scripts
import serial
import time


class SerialController:
    def __init__(self, port, baud=9600):
        self.port = port
        self.baud = baud
        self.ser = None

    def open(self):
        self.ser = serial.Serial(self.port, self.baud, timeout=1)
        time.sleep(2)

    def send(self, cmd):
        if not self.ser or not self.ser.is_open:
            self.open()
        self.ser.write((cmd + "\n").encode())

    def close(self):
        if self.ser and self.ser.is_open:
            self.ser.close()
