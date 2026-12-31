#!/usr/bin/env python3
"""Start the collector and two sensors in one terminal. Ctrl+C stops them all.

    python run_all.py            # services only
    python run_all.py --sim 600  # also run the attack simulator (600 attempts)
"""
import argparse
import subprocess
import sys
import time

from common import HERE

PY = sys.executable


def main():
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--sim", type=int, default=0, help="attempts for the simulator (0 = none)")
    a = ap.parse_args()

    cmds = [[PY, "collector.py"],
            [PY, "sensor.py", "--name", "s1", "--port", "2323"],
            [PY, "sensor.py", "--name", "s2", "--port", "2324"]]
    procs = []
    try:
        for i, c in enumerate(cmds):
            procs.append(subprocess.Popen(c, cwd=HERE))
            time.sleep(0.7 if i == 0 else 0.2)
        if a.sim:
            subprocess.run([PY, "attacker_sim.py", "--attempts", str(a.sim)], cwd=HERE)
        print("services running; press Ctrl+C to stop")
        for p in procs:
            p.wait()
    except KeyboardInterrupt:
        pass
    finally:
        for p in procs:
            if p.poll() is None:
                p.terminate()
        for p in procs:
            p.wait()


if __name__ == "__main__":
    main()
