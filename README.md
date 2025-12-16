# SilentOps v1

SilentOps is a small, quiet system monitoring agent written in Python.

It is designed to run locally on a single machine and keep an eye on basic system health without dashboards, cloud services, or constant notifications.

SilentOps logs information calmly and only raises alerts when something genuinely needs attention.

---

## What SilentOps v1 Monitors

SilentOps v1 checks the following at a regular interval:

- Disk usage
- CPU usage
- RAM usage
- Internet connectivity (simple uptime check)
- Backup file or folder presence

All checks are local and read-only.

---

## Design Goals

SilentOps was built with a few simple principles:

- One machine, one owner
- No accounts, no cloud, no telemetry
- Calm output (no alert spam)
- Easy to understand and modify
- Runs reliably for long periods

This is intentionally not an enterprise monitoring system.

---

## Requirements

- Python 3.x
- Windows (tested on Windows with PowerShell)
- No third-party Python dependencies

---

## How to Run

Clone the repository and enter the project folder:

```powershell
git clone https://github.com/FlyByFloyd/silentops.git
cd silentops
