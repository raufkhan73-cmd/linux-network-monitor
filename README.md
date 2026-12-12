# Linux Network Monitoring and Log Analysis System

An automated network monitoring and log analysis system built with Python on Ubuntu Linux.

The system continuously monitors network connectivity, DNS resolution, and HTTP/HTTPS availability. It collects monitoring results, analyzes recent records, calculates performance statistics, and generates desktop notifications when a service fails or recovers.

Monitoring and analysis tasks are automated using Linux Cron jobs, while JSON-based state management prevents repeated notifications for unchanged service conditions.
## Key Features

- **Network Connectivity Monitoring:** Checks network reachability using ICMP ping.
- **DNS Monitoring:** Verifies domain name resolution using Python's socket module.
- **HTTP/HTTPS Monitoring:** Checks website availability and measures HTTP response time using cURL.
- **Automated Log Collection:** Stores monitoring results with timestamps in a unified log file.
- **Log Analysis:** Analyzes the latest 10 monitoring records and calculates performance statistics.
- **Failure Notifications:** Generates desktop notifications when a monitored service becomes unavailable.
- **Recovery Notifications:** Detects service recovery and generates notifications.
- **Alert History:** Maintains a timestamped record of failure and recovery events.
- **State Management:** Uses JSON to remember previous service states and prevent repeated alerts.
- **Cron Automation:** Automatically executes monitoring every 2 minutes and log analysis every 10 minutes.
## Technologies Used

| Technology | Purpose |
|---|---|
| Python 3 | Network monitoring, automation, log analysis and state management |
| Ubuntu Linux | Operating system and project environment |
| ICMP Ping | Network connectivity monitoring |
| Python Socket | DNS resolution and verification |
| cURL | HTTP/HTTPS availability and response-time monitoring |
| JSON | Persistent storage of previous monitoring states |
| Linux Cron | Automated scheduling of monitoring and analysis scripts |
| Git | Version control and feature-branch workflow |
| GitHub | Source code hosting and project management |
| Bash | Linux command-line operations and automation |
## System Architecture

The system follows an automated monitoring and analysis workflow.

```text
                 Linux Cron Scheduler
                         |
             Every 2 Minutes
                         |
                    monitor.py
                         |
          +--------------+--------------+
          |              |              |
      ICMP Ping       DNS Check      HTTP/HTTPS
          |              |              |
          +--------------+--------------+
                         |
                 Monitoring Results
                         |
                network-monitor.log
                         |
              +----------+-----------+
              |                      |
       analyze.py              Alert Management
              |                      |
       Every 10 Minutes        monitor-state.json
              |                      |
         analyze.log              alert.log
                                     |
                              Desktop Notifications
```

### Workflow Description

1. Cron automatically executes `monitor.py` every 2 minutes.
2. The monitoring script checks network connectivity, DNS resolution and HTTP/HTTPS availability.
3. Monitoring results are stored in `network-monitor.log`.
4. The script compares current service conditions with previously stored states in `monitor-state.json`.
5. When a service changes state, the system records the event in `alert.log` and generates a desktop notification.
6. Cron executes `analyze.py` every 10 minutes.
7. The analysis script processes the latest 10 monitoring records and stores performance statistics in `analyze.log`.
## Project Structure

```text
linux-network-monitor/
│
├── monitor.py       # Monitors network, DNS and HTTP/HTTPS
├── analyze.py       # Analyzes recent monitoring records
├── README.md        # Project documentation
└── .gitignore       # Excludes generated files and runtime data
```

### Generated Runtime Files

The following files are created or updated automatically while the system runs:

| File | Purpose |
|---|---|
| `network-monitor.log` | Stores individual monitoring records |
| `analyze.log` | Stores network analysis reports |
| `alert.log` | Stores timestamped failure and recovery events |
| `monitor-state.json` | Stores the previous states of monitored services |
| `monitor.log` | Captures Cron monitoring output and errors |
| `analyzer-run.log` | Captures Cron analysis output and errors |
## Installation and Prerequisites

### Requirements

- Ubuntu Linux
- Python 3
- Git
- cURL
- ICMP ping utility
- `notify-send` for desktop notifications

### 1. Clone the Repository

```bash
git clone https://github.com/raufkhan73-cmd/linux-network-monitor.git
```

### 2. Navigate to the Project Directory

```bash
cd linux-network-monitor
```

### 3. Install Required System Utilities

```bash
sudo apt update
sudo apt install curl iputils-ping libnotify-bin
```

### 4. Verify Python

```bash
python3 --version
```

The project uses Python's standard library for JSON handling, DNS resolution, timestamps and subprocess management. No external Python packages are currently required.
## Running the Scripts

Navigate to the project directory:

```bash
cd /home/rauf/linux-practice
```

### 1. Run Network Monitoring

```bash
python3 monitor.py
```

This executes the monitoring process once and:
- Checks network connectivity.
- Verifies DNS resolution.
- Checks HTTP/HTTPS availability.
- Records monitoring results.
- Checks service states and generates alerts when necessary.

### 2. Run Log Analysis

```bash
python3 analyze.py
```

This analyzes the latest 10 monitoring records and generates a performance report.

### Configuration Note

The current scripts use absolute file paths configured for `/home/rauf/linux-practice`. If you install the project in another directory, update the corresponding file paths in the Python scripts.
## Cron Automation

Linux Cron is used to schedule network monitoring and log analysis automatically.

The project uses the following Cron jobs:

| Schedule | Task | Script |
|---|---|---|
| Every 2 minutes | Network monitoring | `monitor.py` |
| Every 10 minutes | Log analysis | `analyze.py` |

### Cron Configuration

```bash
*/2 * * * * /usr/bin/python3 /home/rauf/linux-practice/monitor.py
*/10 * * * * /usr/bin/python3 /home/rauf/linux-practice/analyze.py
```

### Managing Cron Jobs

View scheduled jobs:

```bash
crontab -l
```

Edit scheduled jobs:

```bash
crontab -e
```

Check Cron service status:

```bash
systemctl status cron
```

Cron allows the monitoring and analysis processes to execute automatically without requiring manual intervention.
## Monitoring and Alert Examples

### Successful Monitoring

Example monitoring results:

```text
PING=REACHABLE
Target=1.1.1.1
Latency=5.06 ms
DNS=WORKING
Domain=google.com
HTTP=200
Response_Time=1.325146 seconds
```

### Failure Alert

When a monitored service becomes unavailable, the system generates a desktop notification and records the event.

Example `alert.log` entry:

```text
2026-12-12 23:51:34 | PING | FAILURE | PING monitoring has failed.
```

### Recovery Alert

When the service becomes available again, the system generates a recovery notification.

Example `alert.log` entry:

```text
2026-12-12 23:54:01 | PING | RECOVERED | PING monitoring has recovered.
```

These timestamped events provide a history of service interruptions and recoveries, making it easier to investigate network availability.
