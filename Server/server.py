import socket
import multiprocessing as mp
import os

HOST = os.getenv("HOST", "0.0.0.0")
PORT = int(os.getenv("PORT", "9000"))
NUM_PROCESSES = 12
MAX_N = int(os.getenv("MAX_N", "1000000"))

def collatz_steps(n: int) -> int:
    steps = 0
    while n != 1:
        if n % 2 == 0:
            n //= 2
        else:
            n = 3 * n + 1
        steps += 1
    return steps


def worker(start: int, end: int, out_q: mp.Queue):
    total = 0
    for n in range(start, end):
        total += collatz_steps(n)
    out_q.put(total)


def avg_steps(N: int) -> int:
    chunk = N // NUM_PROCESSES
    processes = []
    q = mp.Queue()

    for i in range(NUM_PROCESSES):
        start = i * chunk + 1
        end = (i + 1) * chunk + 1 if i != NUM_PROCESSES - 1 else N + 1
        p = mp.Process(target=worker, args=(start, end, q))
        processes.append(p)
        p.start()

    total_steps = 0
    for _ in range(NUM_PROCESSES):
        total_steps += q.get()

    for p in processes:
        p.join()

    return total_steps // N


def main():
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as server:
        server.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
        server.bind((HOST, PORT))
        server.listen()
        print(f"Server listening on {HOST}:{PORT}")

        while True:
            conn, addr = server.accept()
            print("Connected:", addr)

            with conn:
                while True:
                    data = conn.recv(1024)
                    if not data:
                        break

                    try:
                        N = int(data.decode().strip())
                        if N <= 0 or N > MAX_N:
                            raise ValueError
                    except ValueError:
                        conn.sendall(b"Invalid N\n")
                        continue

                    result = avg_steps(N)
                    conn.sendall(f"{result}\n".encode())


if __name__ == "__main__":
    mp.set_start_method("spawn")
    main()