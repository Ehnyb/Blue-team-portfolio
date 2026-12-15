#!/usr/bin/env python3
"""Build a simple dashboard image from auth.log (stand-in for SIEM panels)."""
import re, sys
from collections import Counter
from datetime import datetime
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
F = re.compile(r"^([A-Z][a-z]{2})\s+(\d+)\s+(\d{2}):(\d{2}).*Failed password for (?:invalid user )?(\S+) from (\S+)")
buckets, ips, users = Counter(), Counter(), Counter()
for line in open(sys.argv[1]):
    m = F.match(line)
    if m:
        h, mi = int(m.group(3)), int(m.group(4))
        buckets[h*60 + (mi//10)*10] += 1; ips[m.group(6)] += 1; users[m.group(5)] += 1
fig, ax = plt.subplots(1, 3, figsize=(15, 4))
xs = sorted(buckets); ax[0].bar([f"{x//60:02d}:{x%60:02d}" for x in xs], [buckets[x] for x in xs], color="#b4442b")
ax[0].set_title("Failed SSH logins per 10 min (sftp01)"); ax[0].tick_params(axis="x", rotation=90, labelsize=6)
ax[1].barh(list(ips)[::-1], [ips[i] for i in list(ips)[::-1]], color="#2b6cb4"); ax[1].set_title("Top source IPs")
top = users.most_common(8); ax[2].barh([u for u,_ in top][::-1], [c for _,c in top][::-1], color="#6a8f3a"); ax[2].set_title("Targeted usernames")
plt.tight_layout(); plt.savefig(sys.argv[2], dpi=130)
