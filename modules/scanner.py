#!/usr/bin/env python3
import socket
import sys
from datetime import datetime

def scan_target(target, ports=[21, 22, 80, 443, 8080]):
    print(f"[PREDATOR] Initiating reconnaissance target: {target}")
    print(f"[PREDATOR] Scan timestamp: {datetime.now()}")
    print("-" * 50)
    
    try:
        for port in ports:
            s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
            s.settimeout(1.0)
            result = s.connect_ex((target, port))
            if result == 0:
                print(f"[ALERT] Port {port}: OPEN (Potential Vector)")
            s.close()
    except socket.gaierror:
        print("[ERROR] Hostname could not be resolved.", file=sys.stderr)
    except socket.error:
        print("[ERROR] Could not connect to server.", file=sys.stderr)

if __name__ == "__main__":
    target_ip = sys.argv[1] if len(sys.argv) > 1 else "127.0.0.1"
    scan_target(target_ip)
