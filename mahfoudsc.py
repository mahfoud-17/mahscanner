import subprocess
from concurrent.futures import ThreadPoolExecutor

def ping(ip):
    result = subprocess.run(
        ['ping', '-c', '1', ip],
        capture_output=True,
        text=True
    )
    if "ttl=" in result.stdout:
        print(ip)
print("mahfoud ip scanner")
print("Scanning...")

with ThreadPoolExecutor(max_workers=100) as executor:
    ips = ["192.168.1." + str(a) for a in range(1, 255)]
    executor.map(ping, ips)

print("cbon hado homa ga3 les address ip")