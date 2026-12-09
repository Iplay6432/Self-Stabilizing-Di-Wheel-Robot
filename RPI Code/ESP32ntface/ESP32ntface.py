import serial
import time

class ESP32ntface(serial):
    def __init__(self, port, baudrate=115200):
        self.port = port
        self.baudrate = baudrate
        
        try:
            super().Serial.__init__(self.port, self.baudrate)
        except super().SerialException as e:
            print(f"Error opening serial port {self.port}: {e}")
            return False
        except ValueError as e:
            print(f"Invalid/Out of range parameters {self.port}, {self.baudrate}: {e}")
            return False
        
        return True
        
    def test_32(self):
        message = "test_ESP32"
        self.ser.write(len(message).to_bytes(1, 'big'))
        self.ser.write(message.encode("utf-8"))
        
        try:
            temp = time.time()
            while(time.time() - temp < 5 and "test_ESP32" not in self.ser.read(100).decode()):
                pass
            delay  = time.time() - temp
            
            if "test_ESP32" not in self.ser.read(100).decode():
                print("ESP32 not responding")
                return -1.0
            return delay
        
        except super().SerialException as e:
            print(f"Error reading from serial port {self.port}: {e}")
            return False    
    
    def set_port(self, port):
        self.port = port
        
        if self.ser.is_open:
            self.ser.close()
        try:
            self.ser = super().Serial(self.port, self.baudrate)
        except super().SerialException as e:
            print(f"Error opening serial port {self.port}: {e}")
            return False
        except ValueError as e:
            print(f"Invalid/Out of range parameters {self.port}, {self.baudrate}: {e}")
            return False
        return True
    
    def set_baudrate(self, baudrate):
        self.baudrate = baudrate
        if self.ser.is_open:
            self.ser.close()
        try:
            self.ser = super().Serial(self.port, self.baudrate)
        except super().SerialException as e:
            print(f"Error opening serial port {self.port}: {e}")
            return False
        except ValueError as e:
            print(f"Invalid/Out of range parameters {self.port}, {self.baudrate}: {e}")
            return False
        
        return True