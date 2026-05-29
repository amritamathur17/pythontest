"""
Converted from:
CWE121_Stack_Based_Buffer_Overflow__CWE129_connect_socket_01.c

CWE-121: Stack Based Buffer Overflow
Python version demonstrating:
- Bad source + bad sink
- Good source + bad sink
- Bad source + good sink
"""

import socket
import random

TCP_PORT = 27015
IP_ADDRESS = "127.0.0.1"


# -----------------------------
# BAD FUNCTION
# -----------------------------
def bad():
    data = -1

    try:
        # POTENTIAL FLAW: Read data using a socket
        with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
            s.connect((IP_ADDRESS, TCP_PORT))

            recv_data = s.recv(1024).decode().strip()

            # Convert to int
            data = int(recv_data)

    except Exception as e:
        print(f"Socket error: {e}")

    buffer = [0] * 10

    # POTENTIAL FLAW:
    # Only checking lower bound
    if data >= 0:
        try:
            buffer[data] = 1
        except IndexError:
            print("ERROR: Buffer overflow / index out of bounds")

        print("Buffer values:")
        for value in buffer:
            print(value)

    else:
        print("ERROR: Array index is negative")


# -----------------------------
# GOOD SOURCE + BAD SINK
# -----------------------------
def goodG2B():
    # FIX:
    # Use safe value
    data = 7

    buffer = [0] * 10

    # Still improper validation
    if data >= 0:
        buffer[data] = 1

        print("Buffer values:")
        for value in buffer:
            print(value)

    else:
        print("ERROR: Array index is negative")


# -----------------------------
# BAD SOURCE + GOOD SINK
# -----------------------------
def goodB2G():
    data = -1

    try:
        # POTENTIAL FLAW:
        # Read from socket
        with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
            s.connect((IP_ADDRESS, TCP_PORT))

            recv_data = s.recv(1024).decode().strip()

            data = int(recv_data)

    except Exception as e:
        print(f"Socket error: {e}")

    buffer = [0] * 10

    # FIX:
    # Proper bounds checking
    if 0 <= data < 10:
        buffer[data] = 1

        print("Buffer values:")
        for value in buffer:
            print(value)

    else:
        print("ERROR: Array index is out-of-bounds")


# -----------------------------
# MAIN
# -----------------------------
if __name__ == "__main__":
    random.seed()

    print("Calling goodG2B()...")
    goodG2B()
    print("Finished goodG2B()\n")

    print("Calling goodB2G()...")
    goodB2G()
    print("Finished goodB2G()\n")

    print("Calling bad()...")
    bad()
    print("Finished bad()")
