#!/usr/bin/env python3
"""Honeypot sensor: a fake Telnet-style login service.

It never gives access. It only records every login attempt and forwards it to
the collector over a TCP socket. One thread handles each attacker connection.

    python sensor.py --name s1 --port 2323
"""
import argparse
import json
import queue
import re
import socket
import socketserver
import threading
import time

from common import COLLECTOR_ADDR, MAX_LINE

BANNER = b"Ubuntu 20.04.6 LTS\r\n"
MAX_TRIES = 3
CTRL = re.compile(r"[\x00-\x1f\x7f]")


class Forwarder(threading.Thread):
    """Sends events to the collector over ONE persistent connection, in batches."""

    def __init__(self, addr):
        super().__init__(daemon=True)
        self.addr = addr
        self.q = queue.Queue(maxsize=20000)
        self.dropped = 0

    def send(self, line):
        try:
            self.q.put_nowait(line)
        except queue.Full:
            self.dropped += 1

    def run(self):
        sock = None
        while True:
            batch = [self.q.get()]
            try:
                while len(batch) < 500:
                    batch.append(self.q.get_nowait())
            except queue.Empty:
                pass
            data = b"".join(batch)
            while True:  # retry until the collector accepts the batch
                try:
                    if sock is None:
                        sock = socket.create_connection(self.addr, timeout=5)
                    sock.sendall(data)
                    break
                except OSError:
                    if sock:
                        sock.close()
                    sock = None
                    time.sleep(1)


class Handler(socketserver.StreamRequestHandler):
    timeout = 20  # drop slow or idle attackers

    def handle(self):
        srv = self.server
        if not srv.slots.acquire(blocking=False):   # too many connections
            return
        try:
            self.session()
        except OSError:
            pass
        finally:
            srv.slots.release()

    def readline(self):
        raw = self.rfile.readline(MAX_LINE)
        if not raw:
            return None
        return CTRL.sub("", raw.decode("utf-8", "replace"))[:64]

    def session(self):
        send = self.connection.sendall
        ip = self.client_address[0]
        send(BANNER)
        for _ in range(MAX_TRIES):
            send(b"login: ")
            user = self.readline()
            if user is None:
                return
            send(b"Password: ")
            pwd = self.readline()
            if pwd is None:
                return
            self.server.record(ip, user, pwd)
            send(b"\r\nLogin incorrect\r\n")


class SensorServer(socketserver.ThreadingTCPServer):
    allow_reuse_address = True
    daemon_threads = True
    request_queue_size = 128

    def __init__(self, addr, name, forwarder, max_conn=200):
        super().__init__(addr, Handler)
        self.name = name
        self.port = addr[1]
        self.forwarder = forwarder
        self.slots = threading.BoundedSemaphore(max_conn)

    def record(self, ip, user, pwd):
        event = {"ts": round(time.time(), 3), "sensor": self.name, "ip": ip,
                 "user": user, "pass": pwd, "port": self.port}
        self.forwarder.send(json.dumps(event, separators=(",", ":")).encode() + b"\n")


def main():
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--name", default="s1")
    ap.add_argument("--host", default="127.0.0.1")
    ap.add_argument("--port", type=int, default=2323)
    ap.add_argument("--collector", default=f"{COLLECTOR_ADDR[0]}:{COLLECTOR_ADDR[1]}")
    a = ap.parse_args()
    host, port = a.collector.rsplit(":", 1)
    fwd = Forwarder((host, int(port)))
    fwd.start()
    with SensorServer((a.host, a.port), a.name, fwd) as srv:
        print(f"[{a.name}] listening on {a.host}:{a.port} -> collector {a.collector}")
        try:
            srv.serve_forever()
        except KeyboardInterrupt:
            print(f"\n[{a.name}] stopped (dropped events: {fwd.dropped})")


if __name__ == "__main__":
    main()
