#stateless server
import socket

with socket.socket() as server:
    server.bind(("localhost", 5001))
    server.listen(1)
    print("stateless server is running..")
    print("Waiting for client....")

    while True:
        conn, address = server.accept()
        print("Client connected:", address)
        with conn:
            if data := conn.recv(1024).decode():
                counter = int(data) + 1
                print("Updated Counter:", counter)
                conn.send(str(counter).encode())