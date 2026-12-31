#!/usr/bin/env python3
"""Generate a large synthetic log in the same format as the collector's log.

Used only for benchmarking serial vs MPI analysis.

    python generate_big_log.py --lines 1000000 --out big.log
"""
import argparse
import random
import time


def main():
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--lines", type=int, default=1_000_000)
    ap.add_argument("--out", default="big.log")
    ap.add_argument("--ips", type=int, default=5000)
    ap.add_argument("--sensors", type=int, default=3)
    ap.add_argument("--seed", type=int, default=1)
    a = ap.parse_args()

    rng = random.Random(a.seed)
    ips = [f"{rng.randint(1, 223)}.{rng.randint(0, 255)}.{rng.randint(0, 255)}.{rng.randint(1, 254)}"
           for _ in range(a.ips)]
    ip_w = [1 / (i + 1) for i in range(a.ips)]          # few IPs do most of the attacks
    users = ["root", "admin", "user", "test", "oracle", "ubuntu", "pi", "guest",
             "postgres", "ftp"] + [f"user{i}" for i in range(200)]
    user_w = [50, 40, 20, 15, 8, 8, 6, 5, 4, 3] + [0.2] * 200
    pwds = ["123456", "password", "admin", "root", "12345678", "qwerty", "letmein",
            "toor", "1234", "pass"] + [f"pw{i}" for i in range(500)]
    pwd_w = [50, 40, 30, 25, 15, 12, 10, 8, 6, 5] + [0.1] * 500
    sensors = [(f"s{i + 1}", 2323 + i) for i in range(a.sensors)]

    fmt = '{"ts":%.3f,"sensor":"%s","ip":"%s","user":"%s","pass":"%s","port":%d}\n'
    ts = time.time() - 86400
    step = 2 * 86400 / a.lines          # spans about one day
    chunk = 100_000
    t0 = time.perf_counter()
    with open(a.out, "w") as f:
        for start in range(0, a.lines, chunk):
            n = min(chunk, a.lines - start)
            c_ip = rng.choices(ips, ip_w, k=n)
            c_us = rng.choices(users, user_w, k=n)
            c_pw = rng.choices(pwds, pwd_w, k=n)
            c_se = rng.choices(sensors, k=n)
            out = []
            for i in range(n):
                ts += rng.random() * step
                s = c_se[i]
                out.append(fmt % (ts, s[0], c_ip[i], c_us[i], c_pw[i], s[1]))
            f.write("".join(out))
    print(f"wrote {a.lines} lines to {a.out} in {time.perf_counter() - t0:.1f}s")


if __name__ == "__main__":
    main()
