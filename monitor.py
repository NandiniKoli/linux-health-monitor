"""
monitor.py - Linux System Health Monitor

WHAT THIS DOES
---------------
Continuously checks CPU, memory, and disk usage on this machine.
Logs every check to health.log. Prints a warning to the terminal
(and logs it as a WARNING) whenever any metric crosses its
threshold, so problems get caught early instead of only being
noticed after a crash.

HOW TO RUN
-----------
    python3 monitor.py

Press Ctrl+C to stop.

CONFIG
-------
Adjust CHECK_INTERVAL_SECONDS and the *_THRESHOLD values below to
change how often it checks and what counts as "unhealthy".
"""

import psutil
import time
import logging
from datetime import datetime

# ─── Configuration ───────────────────────────────────────────
CHECK_INTERVAL_SECONDS = 10
CPU_THRESHOLD = 85      # percent
MEM_THRESHOLD = 85      # percent
DISK_THRESHOLD = 90     # percent
DISK_PATH = "/"         # which mount point to check disk usage for
LOG_FILE = "health.log"

# ─── Logging setup ───────────────────────────────────────────
logger = logging.getLogger("health_monitor")
logger.setLevel(logging.INFO)

file_handler = logging.FileHandler(LOG_FILE)
file_handler.setFormatter(logging.Formatter("%(asctime)s %(levelname)s %(message)s"))

console_handler = logging.StreamHandler()
console_handler.setFormatter(logging.Formatter("%(asctime)s %(levelname)s %(message)s"))

logger.addHandler(file_handler)
logger.addHandler(console_handler)


def check_health():
    """Read current CPU/memory/disk stats and return them as a dict."""
    cpu = psutil.cpu_percent(interval=1)
    mem = psutil.virtual_memory().percent
    disk = psutil.disk_usage(DISK_PATH).percent
    return {"cpu": cpu, "mem": mem, "disk": disk}


def evaluate(stats):
    """Compare stats against thresholds. Returns a list of warning strings (empty if healthy)."""
    warnings = []
    if stats["cpu"] > CPU_THRESHOLD:
        warnings.append(f"CPU usage high: {stats['cpu']}% (threshold {CPU_THRESHOLD}%)")
    if stats["mem"] > MEM_THRESHOLD:
        warnings.append(f"Memory usage high: {stats['mem']}% (threshold {MEM_THRESHOLD}%)")
    if stats["disk"] > DISK_THRESHOLD:
        warnings.append(f"Disk usage high: {stats['disk']}% (threshold {DISK_THRESHOLD}%)")
    return warnings


def send_alert(message):
    """Alert delivery. Currently logs at WARNING level. Swap this out for Telegram/email later."""
    logger.warning(f"ALERT: {message}")


def main():
    logger.info(
        f"Starting health monitor | interval={CHECK_INTERVAL_SECONDS}s "
        f"| thresholds: CPU>{CPU_THRESHOLD}% MEM>{MEM_THRESHOLD}% DISK>{DISK_THRESHOLD}%"
    )
    try:
        while True:
            stats = check_health()
            logger.info(
                f"CPU: {stats['cpu']}% | MEM: {stats['mem']}% | DISK: {stats['disk']}%"
            )
            warnings = evaluate(stats)
            for w in warnings:
                send_alert(w)
            time.sleep(CHECK_INTERVAL_SECONDS)
    except KeyboardInterrupt:
        logger.info("Health monitor stopped by user.")


if __name__ == "__main__":
    main()



