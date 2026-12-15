#!/usr/bin/env python3
"""Generate a reproducible, fictional sshd auth.log for the Kudzu Ridge Steel Co. simulation.
All IPs are RFC 5737 documentation ranges or private lab ranges. Nothing here is real traffic."""
import random
from datetime import datetime, timedelta
random.seed(42)
HOST, DAY = "sftp01", datetime(2026, 11, 17)
ev = []  # (datetime, message)
pid = [2000]
def add(t, msg):
    pid[0] += 1
    ev.append((t, f"{t.strftime('%b %d %H:%M:%S')} {HOST} sshd[{pid[0]}]: {msg}"))

def fail(t, user, ip, valid):
    pre = "" if valid else "invalid user "
    add(t, f"Failed password for {pre}{user} from {ip} port {random.randint(30000,60000)} ssh2")

# 1) Burst brute force: 203.0.113.50, 02:14-02:39, 180 attempts, common usernames
users = ["root","admin","ubuntu","test","oracle","postgres","user","git","ftpuser","guest","deploy","pi"]
t0 = DAY.replace(hour=2, minute=14)
for i in range(180):
    u = random.choice(users)
    fail(t0 + timedelta(seconds=i*8 + random.randint(0,3)), u, "203.0.113.50", u == "root")
# 2) Low-and-slow: 198.51.100.23, ~one attempt every 3 min across 3 hours
t0 = DAY.replace(hour=9, minute=0)
for i in range(64):
    u = random.choice(["admin","root","backup","support"])
    fail(t0 + timedelta(minutes=i*3, seconds=random.randint(0,40)), u, "198.51.100.23", u == "root")
# 3) Compromise: 192.0.2.77 guesses a REAL service account then succeeds
t0 = DAY.replace(hour=14, minute=3)
for i in range(22):
    fail(t0 + timedelta(seconds=i*20), "svc-drawings", "192.0.2.77", True)
add(t0 + timedelta(seconds=22*20+5), f"Accepted password for svc-drawings from 192.0.2.77 port 51022 ssh2")
# 4) Legitimate activity
for h, m in [(7,31),(10,12),(13,40),(16,5)]:
    add(DAY.replace(hour=h, minute=m), "Accepted publickey for dtaylor from 192.168.50.45 port 49211 ssh2")
fail(DAY.replace(hour=8, minute=2), "mgray", "198.51.100.200", True)
add(DAY.replace(hour=8, minute=2, second=19), "Accepted password for mgray from 198.51.100.200 port 50555 ssh2")
ev.sort(key=lambda x: x[0])
with open("sample-data/auth.log", "w") as f:
    for _, line in ev: f.write(line + "\n")
print(f"wrote {len(ev)} events")
