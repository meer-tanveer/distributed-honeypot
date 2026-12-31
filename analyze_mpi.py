#!/usr/bin/env python3
"""Parallel log analysis with MPI (mpi4py).

1. DECOMPOSE: every rank takes an equal byte range of the file and reads only
   its own part (no rank-0 bottleneck; no data is sent around).
2. COMPUTE:   every rank counts its lines into a local Stats object.
3. REDUCE:    the partial Stats are merged in a tree (about log2(P) steps).

    mpirun -n 4 python analyze_mpi.py honeypot.log
"""
import argparse
import json
import os

from mpi4py import MPI

from common import HERE, LOG_FILE, Stats, print_report


def read_my_lines(path, rank, size):
    """Return the complete lines whose first byte lies in this rank's byte range.
    Together all ranks cover every line exactly once."""
    total = os.path.getsize(path)
    start = total * rank // size
    end = total * (rank + 1) // size
    with open(path, "rb") as f:
        if start > 0:
            f.seek(start - 1)
            f.readline()               # skip the line that belongs to the previous rank
        pos = f.tell()
        if pos >= end:
            return []
        chunk = f.read(end - pos)
        if not chunk.endswith(b"\n"):  # finish the line that crosses our boundary
            chunk += f.readline()
    return chunk.splitlines()


def merge(a, b):
    return a.merge(b)


def main():
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("log", nargs="?", default=LOG_FILE)
    ap.add_argument("--out", default=os.path.join(HERE, "results_mpi.json"))
    ap.add_argument("--quiet", action="store_true")
    a = ap.parse_args()

    comm = MPI.COMM_WORLD
    rank, size = comm.Get_rank(), comm.Get_size()

    comm.Barrier()                     # start all ranks together for fair timing
    t0 = MPI.Wtime()

    local = Stats()
    local.feed(read_my_lines(a.log, rank, size))
    total = comm.reduce(local, op=merge, root=0)

    if rank == 0:
        rep = total.report()
        elapsed = MPI.Wtime() - t0
        with open(a.out, "w") as f:
            json.dump({"mode": "mpi", "procs": size, "elapsed_s": elapsed, "report": rep}, f)
        if not a.quiet:
            print_report(rep, elapsed, "mpi", size)


if __name__ == "__main__":
    main()
