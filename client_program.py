
import socket

def start_client():
    host = "127.0.0.1"
    port = 12345

    client_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

    try:
        # Connect to the server
        client_socket.connect((host, port))
        print("Connected to the server!")

        # Send message to server
        message = "Hello, server!"
        client_socket.sendall(message.encode("utf-8"))

        # Receive response from server
        response = client_socket.recv(1024).decode("utf-8")
        print("Received response:", response)

    except ConnectionRefusedError:
        print("Error: Server is not running!")

    except Exception as e:
        print("Error:", e)

    finally:
        client_socket.close()


start_client()
