# Linux System Health Monitor

A lightweight Python monitoring script that tracks CPU, memory, and disk usage in real time on Linux, logging every check and raising alerts when configurable thresholds are crossed.

## What it does
- Polls CPU / memory / disk usage every 10 seconds using `psutil`
- Logs every check to both the console and `health.log`
- Raises a `WARNING`-level alert when any metric crosses its threshold (default: CPU/MEM 85%, DISK 90%)

## Why
Servers often fail silently — memory leaks, filling disks, CPU exhaustion — with no warning until something crashes. This script catches those conditions early instead of after the fact.

## Usage
```bash
pip install psutil
python3 monitor.py
```
Press `Ctrl+C` to stop.

## Validation
Alert logic was validated by inducing controlled CPU load (multiple `yes > /dev/null &` background processes) and confirming the monitor correctly logged a `WARNING ALERT` once the threshold was crossed.

## Config
Edit the constants at the top of `monitor.py`:
- `CHECK_INTERVAL_SECONDS`
- `CPU_THRESHOLD`, `MEM_THRESHOLD`, `DISK_THRESHOLD`

Testing CodeScope webhook
