# Blue team portfolio

Five security labs follow a fictional steel fabricator through an identity review, a cloud risk assessment and a security investigation. All results are simulated.

## Which sign-in deserves attention first?

The [SSH analysis](blue-team-portfolio/03-linux-log-analysis-siem/results/analysis-output.txt) shows one source with 180 failed logins. My first investigation would be a different source. At 14:10:25, `svc-drawings` signed in successfully from `192.0.2.77` after 22 failures from that address.

I'd check whether the source was an approved automation host, compare the time with scheduled jobs and review the session activity. A stale credential and an unauthorized login could both produce this pattern.

### Reproduce the result

From the repository root, run the [Python analyzer](blue-team-portfolio/03-linux-log-analysis-siem/scripts/auth_log_analyzer.py) against the [sample log](blue-team-portfolio/03-linux-log-analysis-siem/sample-data/auth.log). It uses the Python 3 standard library.

```sh
cd blue-team-portfolio/03-linux-log-analysis-siem
python3 scripts/auth_log_analyzer.py sample-data/auth.log
```

Expect two bursts, one low-and-slow pattern and one alert for a successful sign-in after repeated failures. The alert counts prior failures by source IP across the file, so check account names and event order before drawing conclusions.

## Rack handoff lab · Are two green lights enough?

Both uplinks report **up**, but the simulated switch sees the same spine on both ports. The rack could lose both paths if that spine fails.

Run [the offline checker](labs/rack_check.py) from the repository root with Python 3.9 or later.

```sh
python3 labs/rack_check.py
```

The sample intentionally exits with status 1 and prints:

```text
HOLD
 - Eth50: observed spine-a, expected spine-b
 - Eth50: observed 40G, expected 100G
```

In a local copy, change the second row of `SAMPLE` to `Link("Eth50", "up", "spine-b", 100)` and rerun. Expect `PASS` and exit status 0. Remove that row and the checker flags the missing observation. This exercise compares a snapshot with a plan. It doesn't test live failover.

## Explore the other labs

| Question | Evidence |
| --- | --- |
| Which accounts need review? | [Active Directory audit script](blue-team-portfolio/01-active-directory-user-management/scripts/Get-AccountAudit.ps1) |
| Which cloud risks should be addressed first? | [Risk scores, owners and treatments](blue-team-portfolio/02-azure-grc-risk-assessment/docs/risk-register.csv) |
| Which services are exposed across network zones? | [Port inventory and recommendations](blue-team-portfolio/04-nmap-network-scanning/scans/port-inventory.csv) |
| How should application findings be documented? | [Simulated web assessment](blue-team-portfolio/05-owasp-zap-appsec/findings-report.md) |

[Full scenario and project guide](blue-team-portfolio/README.md)
