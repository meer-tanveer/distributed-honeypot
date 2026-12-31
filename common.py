"""Shared settings and the analysis core.

The same Stats class is used by the serial analyser, every MPI rank and the
live dashboard, so all three always produce identical results.
"""
import heapq
import json
import os
import time
from collections import Counter

HERE = os.path.dirname(os.path.abspath(__file__))
LOG_FILE = os.path.join(HERE, "honeypot.log")
COLLECTOR_ADDR = ("127.0.0.1", 5000)
WINDOW = 60            # seconds per brute-force window
BRUTE_THRESHOLD = 10   # attempts from one IP inside one window
TOP_N = 10
MAX_LINE = 512         # bytes; longer log lines are rejected


def top_n(counter, n=TOP_N):
    """Top n items. Ties are broken by key so every run gives the same order.
    Uses a heap: O(m log n) for m distinct keys."""
    return heapq.nsmallest(n, counter.items(), key=lambda kv: (-kv[1], kv[0]))


class Stats:
    """Counters built from log lines. Every operation is O(1) per line."""
    __slots__ = ("total", "bad", "ips", "users", "passwords",
                 "sensors", "hours", "ip_min")

    def __init__(self):
        self.total = 0
        self.bad = 0
        self.ips = Counter()
        self.users = Counter()
        self.passwords = Counter()
        self.sensors = Counter()
        self.hours = Counter()    # epoch hour -> attempts
        self.ip_min = Counter()   # (ip, 60 s window) -> attempts

    def feed(self, lines):
        """Count an iterable of raw JSON log lines (bytes)."""
        loads = json.loads
        ips, users, pwds = self.ips, self.users, self.passwords
        sensors, hours, ip_min = self.sensors, self.hours, self.ip_min
        total = bad = 0
        for line in lines:
            try:
                e = loads(line)
                ip = e["ip"]
                ts = int(e["ts"])
                user = e["user"]
                pwd = e["pass"]
                sensor = e["sensor"]
            except (ValueError, KeyError, TypeError, OverflowError):
                bad += 1
                continue
            total += 1
            ips[ip] += 1
            users[user] += 1
            pwds[pwd] += 1
            sensors[sensor] += 1
            hours[ts // 3600] += 1
            ip_min[(ip, ts // WINDOW)] += 1
        self.total += total
        self.bad += bad

    def merge(self, other):
        """Add another Stats into this one (used by the MPI reduction)."""
        self.total += other.total
        self.bad += other.bad
        self.ips.update(other.ips)
        self.users.update(other.users)
        self.passwords.update(other.passwords)
        self.sensors.update(other.sensors)
        self.hours.update(other.hours)
        self.ip_min.update(other.ip_min)
        return self

    def brute_force(self):
        """IPs with >= BRUTE_THRESHOLD attempts in one window: (ip, peak, windows)."""
        found = {}
        for (ip, _), c in self.ip_min.items():
            if c >= BRUTE_THRESHOLD:
                peak, n = found.get(ip, (0, 0))
                found[ip] = (max(peak, c), n + 1)
        return sorted(((ip, p, n) for ip, (p, n) in found.items()),
                      key=lambda r: (-r[1], r[0]))

    def report(self):
        flagged = self.brute_force()
        return {
            "total": self.total,
            "malformed": self.bad,
            "unique_ips": len(self.ips),
            "top_ips": top_n(self.ips),
            "top_users": top_n(self.users),
            "top_passwords": top_n(self.passwords),
            "per_sensor": sorted(self.sensors.items()),
            "per_hour": [(time.strftime("%Y-%m-%d %H:00", time.gmtime(h * 3600)), c)
                         for h, c in sorted(self.hours.items())],
            "brute_force_count": len(flagged),
            "brute_force": flagged[:20],
        }


def print_report(rep, elapsed, mode, procs):
    print(f"[{mode}] processes={procs} time={elapsed:.3f}s "
          f"attempts={rep['total']} unique_ips={rep['unique_ips']} "
          f"malformed={rep['malformed']}")
    for title, key in (("Top IPs", "top_ips"), ("Top usernames", "top_users"),
                       ("Top passwords", "top_passwords")):
        row = ", ".join(f"{k} ({v})" for k, v in rep[key][:5])
        print(f"  {title}: {row}")
    print(f"  Per sensor: {dict(rep['per_sensor'])}")
    print(f"  Brute-force IPs flagged: {rep['brute_force_count']}")
    for ip, peak, n in rep["brute_force"][:5]:
        print(f"    {ip}: peak {peak} attempts/min in {n} window(s)")


def read_new(path, offset, limit=32 << 20):
    """Read only the complete lines appended after `offset`. Returns (lines, new_offset)."""
    try:
        size = os.path.getsize(path)
    except OSError:
        return [], 0
    if size < offset:      # file was truncated
        offset = 0
    if size == offset:
        return [], offset
    with open(path, "rb") as f:
        f.seek(offset)
        data = f.read(min(size - offset, limit))
    cut = data.rfind(b"\n")
    if cut < 0:
        return [], offset
    return data[:cut].split(b"\n"), offset + cut + 1
