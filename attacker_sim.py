#!/usr/bin/env python3
"""Attack simulator for testing. It only talks to YOUR sensors on localhost.

Attackers get different source IPs (127.0.1.x work on Linux loopback without
root). A few "aggressive" attackers send most of the traffic, so the analysis
has real patterns (and brute-force IPs) to find.

    python attacker_sim.py --attempts 600 --ports 2323 2324
"""
import argparse
import random
import socket
import threading
import time

USERS = ["root", "admin", "user", "test", "oracle", "ubuntu", "pi", "guest",
         "postgres", "ftp", "support", "administrator"]
PASSWORDS = ["123456", "password", "admin", "root", "12345678", "qwerty",
             "letmein", "toor", "1234", "pass", "raspberry", "welcome"]


def session(port, src_ip, creds):
    """One connection = up to 3 login attempts."""
    with socket.socket() as s:
        s.settimeout(5)
        s.bind((src_ip, 0))
        s.connect(("127.0.0.1", port))
        s.sendall("".join(f"{u}\r\n{p}\r\n" for u, p in creds).encode())
        s.shutdown(socket.SHUT_WR)
        while s.recv(4096):      # drain the prompts until the sensor closes
            pass


def worker(n_sessions, ports, sources, weights, delay, rng):
    for _ in range(n_sessions):
        src = rng.choices(sources, weights)[0]
        creds = [(rng.choice(USERS), rng.choice(PASSWORDS)) for _ in range(3)]
        try:
            session(rng.choice(ports), src, creds)
        except OSError as e:
            print(f"connection failed ({e}); are the sensors running?")
            return
        time.sleep(delay)


def main():
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--attempts", type=int, default=600, help="login attempts in total")
    ap.add_argument("--ports", type=int, nargs="+", default=[2323, 2324])
    ap.add_argument("--attackers", type=int, default=12)
    ap.add_argument("--threads", type=int, default=4)
    ap.add_argument("--delay", type=float, default=0.05, help="seconds between sessions per thread")
    ap.add_argument("--seed", type=int, default=None)
    a = ap.parse_args()

    sources = [f"127.0.1.{i + 1}" for i in range(a.attackers)]
    weights = [10 if i < 3 else 1 for i in range(a.attackers)]   # first 3 are aggressive
    sessions = max(1, a.attempts // 3)
    per_thread = [sessions // a.threads + (i < sessions % a.threads) for i in range(a.threads)]

    t0 = time.perf_counter()
    threads = [threading.Thread(target=worker,
                                args=(n, a.ports, sources, weights, a.delay, random.Random(
                                    None if a.seed is None else a.seed + i)))
               for i, n in enumerate(per_thread)]
    for t in threads:
        t.start()
    for t in threads:
        t.join()
    print(f"sent about {sessions * 3} attempts in {time.perf_counter() - t0:.1f}s")


if __name__ == "__main__":
    main()
