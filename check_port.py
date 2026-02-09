import socket
import threading
import time

def check_port():
    sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    result = sock.connect_ex(('127.0.0.1', 8000))
    sock.close()
    return result == 0

# Wait a bit and then check if the port is open
time.sleep(3)
if check_port():
    print("Port 8000 is open")
else:
    print("Port 8000 is not open")