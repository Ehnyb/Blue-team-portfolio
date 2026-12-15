# 05 · Web Application Scanning with OWASP ZAP (AppSec)

> **Simulated engagement** for fictional *Kudzu Ridge Steel Co.* The findings report is **illustrative of what ZAP would report** for this kind of portal; no live scan export is included. Lab stand-in target: OWASP Juice Shop.

> **Authorization:** only scan apps you own or deliberately vulnerable training apps.

## Objective
Assess the customer-facing quote request portal used by general contractors, triage ZAP alerts against the OWASP Top 10, and give the developer fixes the owner can schedule.

## Setup
```bash
docker run -d -p 127.0.0.1:3000:3000 bkimminich/juice-shop
```

## Workflow
1. Spider and AJAX spider to map the app.
2. Passive scan review (headers, cookies, errors).
3. Authenticated active scan against the lab target only.
4. Triage: confirm true positives, remove false positives, rate by business impact.
5. Report and retest after fixes.

## Automated baseline (CI-friendly)
```bash
docker run --network host -v $(pwd)/reports:/zap/wrk:rw -t ghcr.io/zaproxy/zaproxy:stable \
  zap-baseline.py -t http://localhost:3000 -r baseline.html -J baseline.json
```

## Results
12 alerts: **2 High, 4 Medium, 4 Low, 2 Informational**. Full write-up: [`findings-report.md`](./findings-report.md).

| Top issues | OWASP Top 10 (2021) |
|------------|---------------------|
| SQL Injection (F-01) | A03 Injection |
| Reflected XSS (F-02) | A03 Injection |
| No anti-CSRF tokens (F-03) | A01 Broken Access Control |
| Missing CSP / clickjacking / HSTS headers (F-04, F-05, F-09) | A05 Security Misconfiguration |
| Vulnerable JS library (F-06) | A06 Vulnerable and Outdated Components |
| Cookie flags (F-07, F-08) | A07 Identification and Authentication Failures / A01 Broken Access Control |

## Remediation assets
- [`remediation/parameterized-query.py`](./remediation/parameterized-query.py)
- [`remediation/nginx-security-headers.conf`](./remediation/nginx-security-headers.conf)

## Why it matters to a steel fabricator
The portal is the public front door: contractors submit bid details and contact info. A compromised portal enables data theft and convincing phishing against the company's customers and staff, and phishing is the top ransomware entry route in Project 2's risk register.

## Lessons learned
- Passive findings (headers) are quick wins; injection issues need code changes and a retest.
- Scanner output needs human triage and business context.
- Add a ZAP baseline to every release so fixes stay fixed.
