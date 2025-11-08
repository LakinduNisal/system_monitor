#!/usr/bin/env python3
"""
Simple terminal system monitor – only the numbers update.
Tested on Windows / Linux / macOS
"""

import time
import psutil
import os

# ---------- helper ----------
def clear():
    # Windows: cls   –  Unix: clear
    os.system('cls' if os.name == 'nt' else 'clear')

# ---------- network ----------
def net_mbps(interval=1):
    """Return (download_MB/s, upload_MB/s) since last call."""
    t0, (rx0, tx0) = time.time(), psutil.net_io_counters()[:2]
    time.sleep(interval)
    t1, (rx1, tx1) = time.time(), psutil.net_io_counters()[:2]
    delta = t1 - t0
    down = (rx1 - rx0) / delta / 1024 / 1024   # MB/s
    up   = (tx1 - tx0) / delta / 1024 / 1024
    return down, up

# ---------- main loop ----------
def main():
    while True:
        # ---- collect ----
        cpu  = psutil.cpu_percent(interval=None)
        mem  = psutil.virtual_memory()
        down, up = net_mbps(1)          # sleeps 1 s inside

        # ---- draw ----
        clear()
        print("=" * 50)
        print("SYSTEM USAGE MONITOR")
        print("=" * 50)
        print(f"CPU usage : {cpu:5.1f} %")
        print(f"RAM usage : {mem.percent:5.1f} %  ({mem.used/1024**3:.2f} / {mem.total/1024**3:.2f} GB)")
        print(f"Download  : {down:5.2f} MB/s")
        print(f"Upload    : {up:5.2f} MB/s \n")
        print("(Ctrl+C to quit)")

if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\nBye.")
