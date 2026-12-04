import json
import socket
import time
from datetime import datetime

CONFIG_FILE = '/data/servers.json'
STATUS_FILE = '/data/status.json'

def check_server(host, port, timeout=2):
    try:
        with socket.create_connection((host, port), timeout=timeout):
            return "Online"
    except Exception:
        return "Offline"

def main():
    print("Starting Server Monitoring Service...")
    while True:
        try:
            with open(CONFIG_FILE, 'r', encoding='utf-8') as f:
                servers = json.load(f)

            results = []
            now = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

            for srv in servers:
                status = check_server(srv['host'], srv['port'])
                results.append({
                    "name": srv['name'],
                    "host": srv['host'],
                    "port": srv['port'],
                    "status": status,
                    "last_checked": now
                })

            with open(STATUS_FILE, 'w', encoding='utf-8') as f:
                json.dump(results, f, indent=2)

            print(f"[{now}] Checked {len(results)} servers.")
        except Exception as e:
            print(f"Error: {e}")

        time.sleep(5)

if __name__ == '__main__':
    main()