#stateless client
import socket

counter = 0

for i in range(5):
    client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    client.connect(("localhost", 5001))

    client.send(str(counter).encode())

    response = client.recv(1024).decode()

    if response:
        counter = int(response)
        print("counter =", counter)
    else:
        print("No response received from server")

    client.close()