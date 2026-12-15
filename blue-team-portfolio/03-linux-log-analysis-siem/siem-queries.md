# SIEM Queries (Splunk SPL and Elastic KQL)

## Splunk
```spl
# Panel 1: failed logins over time
index=linux sourcetype=linux_secure "Failed password" | timechart span=10m count

# Panel 2: top source IPs
index=linux sourcetype=linux_secure "Failed password"
| rex "from (?<src_ip>\d+\.\d+\.\d+\.\d+)" | top limit=10 src_ip

# Alert A: burst brute force (5+ failures in 10 minutes from one IP)
index=linux sourcetype=linux_secure "Failed password"
| rex "from (?<src_ip>\d+\.\d+\.\d+\.\d+)"
| bin _time span=10m | stats count by _time, src_ip | where count >= 5

# Alert B: low-and-slow (25+ failures from one IP in 24h)
index=linux sourcetype=linux_secure "Failed password" earliest=-24h
| rex "from (?<src_ip>\d+\.\d+\.\d+\.\d+)" | stats count by src_ip | where count >= 25

# Alert C: success after repeated failures
index=linux sourcetype=linux_secure ("Failed password" OR "Accepted")
| rex "from (?<src_ip>\d+\.\d+\.\d+\.\d+)"
| eval outcome=if(searchmatch("Accepted"),"success","fail")
| stats count(eval(outcome="fail")) AS fails, count(eval(outcome="success")) AS successes by src_ip
| where fails >= 5 AND successes >= 1
```

## Elastic (KQL)
```
event.dataset : "system.auth" and event.outcome : "failure"
```
Visualize: bar chart of `source.ip`, line chart of failures by 10-minute bucket, table of `user.name`.
