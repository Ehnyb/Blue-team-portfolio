#!/usr/bin/env bash
# Quick one-liners for SSH log triage. Usage: ./quick-analysis.sh /var/log/auth.log
LOG="${1:-/var/log/auth.log}"
echo "== Top 10 source IPs for failed logins =="
grep "Failed password" "$LOG" | grep -oE '([0-9]{1,3}\.){3}[0-9]{1,3}' | sort | uniq -c | sort -rn | head
echo; echo "== Successful logins =="
grep "Accepted" "$LOG" | tail -n 20
