#!/usr/bin/env python3
"""Central collector: receives events from all sensors and writes ONE log file.

One thread per sensor connection. Threads add lines to a shared buffer under a
lock; a flusher thread swaps the buffer out under the same lock and writes it
to disk in batches (no disk I/O while holding the lock).

    python collector.py
"""
import argparse
import json
import socketserver
import threading

from common import COLLECTOR_ADDR, LOG_FILE, MAX_LINE


def validate(raw):
    """Return the line if it is a well-formed event, else None."""
    if len(raw) > MAX_LINE or not raw.endswith(b"\n"):
        return None
    try:
        e = json.loads(raw)
        ok = (isinstance(e, dict)
              and isinstance(e["ts"], (int, float))
              and all(isinstance(e[k], str) for k in ("sensor", "ip", "user", "pass")))
    except (ValueError, KeyError):
        return None
    return raw if ok else None


class Store:
    def __init__(self, path):
        self.fh = open(path, "ab")
        self.lock = threading.Lock()
        self.buf = []
        self.received = 0
        self.rejected = 0

    def add(self, line):
        with self.lock:
            self.buf.append(line)
            self.received += 1

    def reject(self):
        with self.lock:
            self.rejected += 1

    def flush(self):
        with self.lock:                      # swap buffers: O(1) inside the lock
            buf, self.buf = self.buf, []
        if buf:
            self.fh.write(b"".join(buf))
            self.fh.flush()


class Handler(socketserver.StreamRequestHandler):
    def handle(self):
        store = self.server.store
        print(f"[collector] sensor connected: {self.client_address[0]}:{self.client_address[1]}")
        try:
            while True:
                raw = self.rfile.readline(MAX_LINE + 1)
                if not raw:
                    break
                line = validate(raw)
                if line is None:
                    store.reject()
                    if len(raw) > MAX_LINE:   # not a real sensor: drop it
                        break
                    continue
                store.add(line)
        except OSError:
            pass


class CollectorServer(socketserver.ThreadingTCPServer):
    allow_reuse_address = True
    daemon_threads = True
    request_queue_size = 64


def main():
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--host", default=COLLECTOR_ADDR[0])
    ap.add_argument("--port", type=int, default=COLLECTOR_ADDR[1])
    ap.add_argument("--log", default=LOG_FILE)
    a = ap.parse_args()

    store = Store(a.log)
    stop = threading.Event()

    def flusher():
        last = -1
        ticks = 0
        while not stop.wait(0.5):
            store.flush()
            ticks += 1
            if ticks % 10 == 0 and store.received != last:
                last = store.received
                print(f"[collector] events: {store.received}  rejected: {store.rejected}")

    t = threading.Thread(target=flusher, daemon=True)
    t.start()
    with CollectorServer((a.host, a.port), Handler) as srv:
        srv.store = store
        print(f"[collector] listening on {a.host}:{a.port}, writing {a.log}")
        try:
            srv.serve_forever()
        except KeyboardInterrupt:
            pass
    stop.set()
    t.join()
    store.flush()
    store.fh.close()
    print(f"\n[collector] stopped. events: {store.received}, rejected: {store.rejected}")


if __name__ == "__main__":
    main()
