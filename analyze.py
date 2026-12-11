import statistics
import io
import sys

ping_statuses = []
dns_statuses = []
http_statuses = []

# Network Monitoring Log Analyzer

log_file_path = "/home/rauf/linux-practice/network-monitor.log"

with open(log_file_path, "r") as log_file:
    records = log_file.readlines()

latest_records = records[-10:]

if not latest_records:
    print("No monitoring records available. Analysis stopped.")
    sys.exit()

print("Total records analyzed:", len(latest_records))

for record in latest_records:
    print(record.strip())


ping_latencies = []
http_response_times = []

for record in latest_records:
    fields = record.strip().split(" | ")

    record_data = {}

    for field in fields[1:]:
        key, value = field.split("=", 1)
        record_data[key] = value

        # Extract ping latency safely
    latency_value = record_data["Latency"].split()[0]

    if latency_value != "N/A":
        ping_latencies.append(float(latency_value))

    # Extract HTTP response time safely
    http_time_value = record_data["Response_Time"].split()[0]

    if http_time_value not in ("N/A", "FAILED"):
        http_response_times.append(float(http_time_value))

    # Store service statuses
    ping_statuses.append(record_data["PING"])
    dns_statuses.append(record_data["DNS"])

    # Convert HTTP status only when it is numeric
    http_code = record_data["HTTP"]

    if http_code.isdigit():
        http_statuses.append(int(http_code))
    else:
        http_statuses.append(None)

print("\nExtracted Ping Latencies:", ping_latencies)
print("Extracted HTTP Response Times:", http_response_times)

report_output = io.StringIO()
original_stdout = sys.stdout
sys.stdout = report_output

# Performance Analysis

print("\n========== NETWORK HEALTH REPORT ==========")

print("\nPING PERFORMANCE")
print("Successful measurements:", len(ping_latencies), "/", len(latest_records))
print("Availability:", round(
    ping_statuses.count("REACHABLE") / len(latest_records) * 100, 2
), "%")

if ping_latencies:
    print("Average latency:", round(statistics.mean(ping_latencies), 3), "ms")
    print("Minimum latency:", min(ping_latencies), "ms")
    print("Maximum latency:", max(ping_latencies), "ms")
else:
    print("No successful ping measurements available.")

print("\nDNS PERFORMANCE")
print("Success rate:", round(
    dns_statuses.count("WORKING") / len(latest_records) * 100, 2
), "%")

print("\nHTTP PERFORMANCE")
print("Successful measurements:", len(http_response_times), "/", len(latest_records))
http_successes = sum(
    code is not None and 200 <= code < 400
    for code in http_statuses
)

print("Success rate:", round(
    http_successes / len(latest_records) * 100, 2
), "%")

if http_response_times:
    print("Average response time:",
          round(statistics.mean(http_response_times), 3), "seconds")
else:
    print("No successful HTTP measurements available.")

print("============================================")

# Restore normal terminal output
sys.stdout = original_stdout

# Get the captured report
report_text = report_output.getvalue()

# Save report permanently
with open(
    "/home/rauf/linux-practice/analyze.log", "a"
) as report_file:
    report_file.write(report_text + "\n")

# Display confirmation
print("\nReport successfully saved to analyze.log")
