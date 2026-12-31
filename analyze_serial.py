#!/usr/bin/env python3
"""Serial (single-process) log analysis. This is the baseline for the benchmark.

    python analyze_serial.py honeypot.log
"""
import argparse
import json
import os
import time

from common import HERE, LOG_FILE, Stats, print_report


def main():
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("log", nargs="?", default=LOG_FILE)
    ap.add_argument("--out", default=os.path.join(HERE, "results_serial.json"))
    ap.add_argument("--quiet", action="store_true")
    a = ap.parse_args()

    t0 = time.perf_counter()
    stats = Stats()
    with open(a.log, "rb") as f:
        stats.feed(f)                 # lazy line iteration: constant memory
    rep = stats.report()
    elapsed = time.perf_counter() - t0

    with open(a.out, "w") as f:
        json.dump({"mode": "serial", "procs": 1, "elapsed_s": elapsed, "report": rep}, f)
    if not a.quiet:
        print_report(rep, elapsed, "serial", 1)


if __name__ == "__main__":
    main()
