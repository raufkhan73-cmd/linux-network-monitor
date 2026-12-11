import subprocess
from datetime import datetime
import socket

target = "1.1.1.1"

timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

result = subprocess.run(
    ["ping", "-c", "1", target],
    capture_output=True,
    text=True
)

latency = None

if result.returncode == 0:
    status = "REACHABLE"

    for line in result.stdout.splitlines():
        if "time=" in line:
            latency = line.split("time=")[1].split()[0]
            break

    print("Timestamp:", timestamp)
    print(target, "is reachable")
    print("Response time:", latency, "ms")
    print("Ping details:")
    print(result.stdout)

else:
    status = "UNREACHABLE"

    print("Timestamp:", timestamp)
    print(target, "is unreachable")
    print("Ping details:")
    print(result.stdout)

# DNS Monitoring

domain = "google.com"
dns_status = "FAILED"
resolved_ip = "N/A"

try:
    dns_result = socket.getaddrinfo(domain, None)

    dns_status = "WORKING"
    resolved_ip = dns_result[0][4][0]

    print("\nDNS Status:", dns_status)
    print("Domain:", domain)
    print("Resolved IP:", resolved_ip)

except socket.gaierror:
    print("\nDNS Status:", dns_status)
    print("Domain:", domain, "could not be resolved")

# HTTP/HTTPS Monitoring

url = "https://www.google.com"
http_status = "FAILED"
http_response_time = "N/A"

http_result = subprocess.run(
    [
        "curl",
        "-o", "/dev/null",
        "-s",
        "-w", "%{http_code} %{time_total}",
        url
    ],
    capture_output=True,
    text=True
)

if http_result.returncode == 0:
    http_status, http_response_time = http_result.stdout.split()

    print("\nHTTP Status:", http_status)
    print("HTTP Response Time:", float(http_response_time), "seconds")

else:
    print("\nHTTP Monitoring: FAILED")
    print(http_result.stdout)


# Unified Monitoring Log

log_entry = (
    f"{timestamp} | "
    f"PING={status} | "
    f"Target={target} | "
    f"Latency={latency if latency is not None else 'N/A'} ms | "
    f"DNS={dns_status} | "
    f"Domain={domain} | "
    f"Resolved_IP={resolved_ip} | "
    f"HTTP={http_status} | "
    f"Response_Time={http_response_time} seconds\n"
)

with open(
    "/home/rauf/linux-practice/network-monitor.log", "a"
) as log_file:
    log_file.write(log_entry)

print("\nMonitoring result saved to unified log.")

