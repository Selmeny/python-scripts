import socket
from concurrent.futures import ThreadPoolExecutor, as_completed
from datetime import datetime

# Target and port-range, change it for practice
TARGET = "scanme.nmap.org"  # Change to local IP if needed
PORTS = range(1, 1025)  # Common ports 1-1024


def main():
    print(f"Starting scan on {TARGET}")
    print(f"Time started: {datetime.now().strftime('%Y-%m-%d %H-%M-%S')}\n")

    open_ports = []  # Collect open ports here

    with ThreadPoolExecutor(max_workers=100) as executor:
        future_tasks = {executor.submit(scan_port, port): port for port in PORTS}

        for future in as_completed(future_tasks):
            result = future.result()
            if result is not None:
                open_ports.append(result)

    print(f"\nScan finished at: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    print(f"Open ports found: {sorted(open_ports) if open_ports else 'None'}")


def scan_port(port):
    """Try to connect to a single port"""
    sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    sock.settimeout(1)  # Short timeout to prevent hang

    try:
        result = sock.connect_ex((TARGET, port))
        if result == 0:
            print(f"[+] Port {port} is OPEN")
            return port
    except socket.error:
        pass
    finally:
        sock.close()
    return None


if __name__ == "__main__":
    main()
