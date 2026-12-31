#!/usr/bin/env python3
"""Run serial and MPI analysis on the same log, check the results match, and
report time, speedup and efficiency.

    python benchmark.py big.log --procs 1 2 4 --repeats 3
"""
import argparse
import json
import os
import statistics
import subprocess
import sys

from common import HERE, LOG_FILE

PY = sys.executable


def run(cmd):
    subprocess.run(cmd, cwd=HERE, check=True, stdout=subprocess.DEVNULL)


def load(path):
    with open(path) as f:
        return json.load(f)


def draw(rows, path):
    try:
        import matplotlib
        matplotlib.use("Agg")
        import matplotlib.pyplot as plt
    except ImportError:
        return
    labels = [r["label"] for r in rows]
    fig, (a1, a2) = plt.subplots(1, 2, figsize=(6.4, 3), dpi=80)
    a1.bar(labels, [r["time"] for r in rows], color="#4c78a8")
    a1.set_title("Execution time (s)")
    a2.plot([r["procs"] for r in rows], [r["speedup"] for r in rows], "o-", label="measured")
    a2.plot([r["procs"] for r in rows], [r["procs"] for r in rows], "--", label="ideal")
    a2.set_title("Speedup")
    a2.set_xlabel("processes")
    a2.legend()
    fig.tight_layout()
    fig.savefig(path)


def main():
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("log", nargs="?", default=LOG_FILE)
    ap.add_argument("--procs", type=int, nargs="+", default=[1, 2, 4])
    ap.add_argument("--repeats", type=int, default=3)
    a = ap.parse_args()

    ser_out = os.path.join(HERE, "results_serial.json")
    mpi_out = os.path.join(HERE, "results_mpi.json")

    times, base = [], None
    for _ in range(a.repeats):
        run([PY, "analyze_serial.py", a.log, "--out", ser_out, "--quiet"])
        d = load(ser_out)
        times.append(d["elapsed_s"])
        base = d["report"]
    t_serial = statistics.median(times)
    rows = [{"label": "serial", "procs": 1, "time": t_serial, "speedup": 1.0, "efficiency": 1.0}]

    for p in a.procs:
        times = []
        for _ in range(a.repeats):
            run(["mpirun", "-n", str(p), "--oversubscribe", PY, "analyze_mpi.py",
                 a.log, "--out", mpi_out, "--quiet"])
            d = load(mpi_out)
            if d["report"] != base:
                sys.exit(f"ERROR: MPI result with {p} processes differs from the serial result")
            times.append(d["elapsed_s"])
        t = statistics.median(times)
        rows.append({"label": f"mpi-{p}", "procs": p, "time": t,
                     "speedup": t_serial / t, "efficiency": t_serial / t / p})

    print(f"log: {a.log}  ({base['total']} attempts, median of {a.repeats} runs, results verified identical)")
    print(f"{'run':<8}{'procs':>6}{'time (s)':>11}{'speedup':>9}{'efficiency':>12}")
    for r in rows:
        print(f"{r['label']:<8}{r['procs']:>6}{r['time']:>11.3f}{r['speedup']:>9.2f}{r['efficiency']:>12.2f}")

    with open(os.path.join(HERE, "benchmark.json"), "w") as f:
        json.dump(rows, f, indent=2)
    draw(rows, os.path.join(HERE, "benchmark.png"))


if __name__ == "__main__":
    main()
