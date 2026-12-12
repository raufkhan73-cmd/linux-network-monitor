import subprocess
from datetime import datetime
import socket
import json

state_file_path = "/home/rauf/linux-practice/monitor-state.json"
alert_log_path = "/home/rauf/linux-practice/alert.log"

target = "1.1.1.1"

timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

try:
    with open(state_file_path, "r") as state_file:
        previous_states = json.load(state_file)

except FileNotFoundError:
    previous_states = {}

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

    http_status = int(http_status)

    if 200 <= http_status < 400:
        http_status = str(http_status)
        print("\nHTTP Status:", http_status)
        print("HTTP Response Time:", float(http_response_time), "seconds")

    else:
        http_status = str(http_status)
        print("\nHTTP Monitoring: FAILED")
        print("HTTP Error Code:", http_status)

else:
    http_status = "FAILED"
    http_response_time = "N/A"

    print("\nHTTP Monitoring: FAILED")
    print(http_result.stderr)

# Notification State Management

current_states = {
    "PING": "WORKING" if status == "REACHABLE" else "FAILED",
    "DNS": dns_status,
    "HTTP": "WORKING" if http_status.isdigit() and 200 <= int(http_status) < 400 else "FAILED"
}

for service, current_status in current_states.items():

    previous_status = previous_states.get(service)

    if previous_status is None and current_status == "WORKING":
        continue

    if previous_status == current_status:
        continue

    if current_status == "FAILED":
        notification_title = f"{service} FAILURE"
        notification_message = f"{service} monitoring has failed."

    else:
        notification_title = f"{service} RECOVERED"
        notification_message = f"{service} monitoring has recovered."
    
    # Record alert event

    alert_entry = (
        f"{timestamp} | "
        f"{service} | "
        f"{'FAILURE' if current_status == 'FAILED' else 'RECOVERED'} | "
        f"{notification_message}\n"
    )

    with open(alert_log_path, "a") as alert_file:
        alert_file.write(alert_entry)

    subprocess.run([
        "notify-send",
        "-u", "critical" if current_status == "FAILED" else "normal",
        notification_title,
        notification_message
    ])

# Save current monitoring states

with open(state_file_path, "w") as state_file:
    json.dump(current_states, state_file, indent=4)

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

