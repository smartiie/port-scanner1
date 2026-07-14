import socket
import threading
from queue import Queue
import time

print("=" * 50)
print("        PYTHON PORT SCANNER")
print("=" * 50)

target = input("Enter Target IP or Domain: ")

try:
    target_ip = socket.gethostbyname(target)
except socket.gaierror:
    print("Invalid Host!")
    exit()

start_port = int(input("Start Port: "))
end_port = int(input("End Port: "))

print(f"\nScanning {target_ip}...\n")

queue = Queue()

def scan_port(port):
    try:
        s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        s.settimeout(0.5)

        result = s.connect_ex((target_ip, port))

        if result == 0:
            try:
                service = socket.getservbyport(port)
            except:
                service = "Unknown"

            print(f"[OPEN] Port {port:<5} | Service: {service}")

        s.close()

    except:
        pass

def worker():
    while not queue.empty():
        port = queue.get()
        scan_port(port)
        queue.task_done()

for port in range(start_port, end_port + 1):
    queue.put(port)

start_time = time.time()

threads = []

for _ in range(100):
    t = threading.Thread(target=worker)
    t.start()
    threads.append(t)

queue.join()

end_time = time.time()

print("\nScan Completed!")
print(f"Time Taken: {end_time - start_time:.2f} seconds")