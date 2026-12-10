
import socket


def start_server():
    host = "127.0.0.1"
    port = 12345

    server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

    try:
        server_socket.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
        server_socket.bind((host, port))
        server_socket.listen(5)
        print("Server is listening...")

        while True:
            client_socket, addr = server_socket.accept()
            print(f"Connection from {addr} has been established!")

            try:
                data = client_socket.recv(1024)

                if not data:
                    print("Client disconnected.")
                    continue

                data = data.decode("utf-8")
                print(f"Received data: {data}")

                response = "Thank you for connecting to the server!"
                client_socket.sendall(response.encode("utf-8"))

            except (OSError, UnicodeDecodeError) as e:
                print("Connection error:", e)

            else:
                print("Response sent successfully.")

            finally:
                client_socket.close()

    except OSError as e:
        print("Server error:", e)

    except KeyboardInterrupt:
        print("\nServer stopped.")

    finally:
        server_socket.close()
        print("Server socket closed.")


if __name__ == "__main__":
    start_server()
