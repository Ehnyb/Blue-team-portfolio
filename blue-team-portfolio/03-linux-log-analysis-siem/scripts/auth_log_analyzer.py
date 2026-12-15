#!/usr/bin/env python3
"""Detect SSH brute-force activity in Linux auth logs.

Detections
  BURST          >= threshold failures from one IP inside a sliding window (default 10 min)
  LOW-AND-SLOW   many total failures from one IP that never trip the burst rule
  COMPROMISE     successful login from an IP that previously failed >= threshold times
"""
import argparse, csv, re, sys
from collections import defaultdict
from datetime import datetime, timedelta

TS     = re.compile(r"^([A-Z][a-z]{2})\s+(\d+)\s+(\d{2}:\d{2}:\d{2})")
FAILED = re.compile(r"Failed password for (?:invalid user )?(\S+) from (\d{1,3}(?:\.\d{1,3}){3})")
ACCEPT = re.compile(r"Accepted \S+ for (\S+) from (\d{1,3}(?:\.\d{1,3}){3})")

def parse_ts(line):
    m = TS.match(line)
    return datetime.strptime(" ".join(m.groups()), "%b %d %H:%M:%S") if m else None

def max_in_window(times, window):
    best, j = 0, 0
    for i, t in enumerate(times):
        while t - times[j] > window: j += 1
        best = max(best, i - j + 1)
    return best

def analyze(path, window_min):
    times, users, accepts = defaultdict(list), defaultdict(set), []
    with open(path, errors="replace") as fh:
        for line in fh:
            t = parse_ts(line)
            if not t: continue
            m = FAILED.search(line)
            if m:
                u, ip = m.groups(); times[ip].append(t); users[ip].add(u); continue
            m = ACCEPT.search(line)
            if m:
                u, ip = m.groups(); accepts.append((t, u, ip, len(times.get(ip, []))))
    window = timedelta(minutes=window_min)
    rows = []
    for ip, ts in times.items():
        ts.sort()
        rows.append(dict(ip=ip, failures=len(ts), distinct_users=len(users[ip]),
                         max_in_window=max_in_window(ts, window),
                         first=ts[0].strftime("%H:%M:%S"), last=ts[-1].strftime("%H:%M:%S")))
    return sorted(rows, key=lambda r: -r["failures"]), accepts

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("logfile")
    ap.add_argument("--threshold", type=int, default=5, help="failures in window to flag a burst")
    ap.add_argument("--window", type=int, default=10, help="window in minutes")
    ap.add_argument("--slow-total", type=int, default=25, help="total failures to flag low-and-slow")
    ap.add_argument("--csv")
    a = ap.parse_args()
    rows, accepts = analyze(a.logfile, a.window)

    print(f"{'IP':<16}{'Fails':<7}{'Users':<7}{'Max/%dm' % a.window:<9}{'First':<10}{'Last':<10}Detection")
    out = []
    for r in rows:
        det = "BURST" if r["max_in_window"] >= a.threshold else ("LOW-AND-SLOW" if r["failures"] >= a.slow_total else "")
        if det or r["failures"] >= a.threshold:
            print(f"{r['ip']:<16}{r['failures']:<7}{r['distinct_users']:<7}{r['max_in_window']:<9}{r['first']:<10}{r['last']:<10}{det}")
            out.append({**r, "detection": det})
    print("\nPossible compromise (success after repeated failures from same IP):")
    hit = False
    for t, u, ip, prior in accepts:
        if prior >= a.threshold:
            hit = True; print(f"  ALERT {t.strftime('%H:%M:%S')} user={u} ip={ip} prior_failures={prior}")
    if not hit: print("  none")
    if a.csv:
        with open(a.csv, "w", newline="") as f:
            w = csv.DictWriter(f, fieldnames=["ip", "failures", "distinct_users", "max_in_window", "first", "last", "detection"]); w.writeheader(); w.writerows(out)
        print(f"\nWrote {a.csv}")

if __name__ == "__main__":
    sys.exit(main())
