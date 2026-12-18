"""Rack handoff lab | Python 3.9+ | Run with python3 rack_check.py

A fictional rack has two uplinks, one to each of two distinct spines.
Compare a saved switch snapshot with the cabling plan before handoff.
No network access or third-party packages required.

Exercise: fix the two mismatches in SAMPLE. Then remove one row.
A missing observation should trigger a hold, even if the other link is up.
"""
from typing import NamedTuple


class Link(NamedTuple):
    port: str
    state: str
    neighbor: str
    speed_gbps: int


PLAN = {"Eth49": ("spine-a", 100), "Eth50": ("spine-b", 100)}
SAMPLE = [
    Link("Eth49", "up", "spine-a", 100),
    Link("Eth50", "up", "spine-a", 40),
]


def inspect(links):
    """Return every discrepancy in the two-uplink snapshot."""
    issues = []
    seen = set()
    for link in links:
        port = link.port
        if port not in PLAN:
            issues.append(f"{port}: unexpected uplink")
            continue
        if port in seen:
            issues.append(f"{port}: duplicate observation")
        seen.add(port)
        peer, speed = PLAN[port]
        if link.state != "up":
            issues.append(f"{port}: state {link.state}, expected up")
            continue
        if link.neighbor != peer:
            issues.append(f"{port}: observed {link.neighbor}, expected {peer}")
        if link.speed_gbps != speed:
            issues.append(f"{port}: observed {link.speed_gbps}G, expected {speed}G")
    for port in sorted(PLAN.keys() - seen):
        issues.append(f"{port}: missing observation")
    return issues


if __name__ == "__main__":
    issues = inspect(SAMPLE)
    print("HOLD" if issues else "PASS")
    for issue in issues:
        print(" -", issue)
    raise SystemExit(int(bool(issues)))
