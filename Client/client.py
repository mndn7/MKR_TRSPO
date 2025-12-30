import socket
import os
import time

SERVER_HOST = os.getenv("SERVER_HOST", "server")
SERVER_PORT = int(os.getenv("SERVER_PORT", "9000"))
COLLATZ_COUNT = os.getenv("COLLATZ_COUNT", "1000000")

RETRY_DELAY = 2


def connect_with_retry():
    while True:
        try:
            sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
            sock.connect((SERVER_HOST, SERVER_PORT))
            print("Connected to server")
            return sock
        except (ConnectionRefusedError, OSError):
            print("Waiting for server...")
            time.sleep(RETRY_DELAY)


def main():
    sock = connect_with_retry()

    with sock:
        sock.sendall(COLLATZ_COUNT.encode("utf-8"))
        data = sock.recv(1024)
        print("Average Collatz steps:", data.decode("utf-8"))


if __name__ == "__main__":
    main()