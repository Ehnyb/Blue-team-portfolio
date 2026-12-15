# Quote Portal Security Assessment: Findings (Simulated)

**Target:** quote request portal for fictional Kudzu Ridge Steel Co. (lab stand-in: OWASP Juice Shop on localhost)
**Tool:** OWASP ZAP (spider, AJAX spider, passive scan, active scan)
**Note:** findings are illustrative of what a ZAP assessment of an app like this reports. No live scan export is included.

## Summary
| Risk | Count |
|------|-------|
| High | 2 |
| Medium | 4 |
| Low | 4 |
| Informational | 2 |

## Findings

### F-01 SQL Injection · High · OWASP A03 Injection
- **Where:** search/quote lookup parameter
- **Evidence:** a single quote in the parameter caused a database error; boolean payloads changed results.
- **Impact:** read or alter quote and contact data.
- **Fix:** parameterized queries ([example](./remediation/parameterized-query.py)), input validation, least-privilege DB account.

### F-02 Cross Site Scripting (Reflected) · High · A03 Injection
- **Where:** quote search term echoed into the page
- **Impact:** session theft or phishing of contractors using a crafted link.
- **Fix:** context-aware output encoding, CSP, framework auto-escaping.

### F-03 Absence of Anti-CSRF Tokens · Medium · A01 Broken Access Control
- **Where:** quote submission and profile update forms
- **Fix:** CSRF tokens plus SameSite cookies.

### F-04 Content Security Policy (CSP) Header Not Set · Medium · A05 Security Misconfiguration
- **Fix:** deploy a restrictive CSP ([header config](./remediation/nginx-security-headers.conf)).

### F-05 Missing Anti-clickjacking Header · Medium · A05
- **Fix:** `frame-ancestors 'none'` or `X-Frame-Options: DENY`.

### F-06 Vulnerable JavaScript Library · Medium · A06 Vulnerable and Outdated Components
- **Fix:** update the library; add dependency scanning to the release process.

### F-07 Cookie No HttpOnly Flag · Low · A07 Identification and Authentication Failures
- **Fix:** set `HttpOnly` and `Secure` on session cookies.

### F-08 Cookie without SameSite Attribute · Low · A01
- **Fix:** `SameSite=Lax` or `Strict`.

### F-09 Strict-Transport-Security Header Not Set · Low · A05
- **Fix:** enable HSTS after confirming HTTPS everywhere.

### F-10 Server Leaks Version Information · Low · A05
- **Fix:** `server_tokens off` and remove version banners.

### F-11 Application Error Disclosure · Informational · A05
- **Fix:** generic error pages; log details server-side.

### F-12 X-Content-Type-Options Header Missing · Informational · A05
- **Fix:** `X-Content-Type-Options: nosniff`.

## Prioritized remediation plan
| Priority | Items | Effort | Risk reduced |
|----------|-------|--------|--------------|
| Week 1 | F-01, F-02 (code fixes), F-07, F-08 | Developer, 2-3 days | Removes both High findings |
| Week 2 | F-03, F-04, F-05, F-09, F-10, F-12 | Config + small code | Hardens browser defenses |
| Week 3 | F-06, F-11, add ZAP baseline to release checklist | Process | Prevents regression |

## Business context
The quote portal collects contractor names, emails and project details and is a plausible phishing and data-theft entry point. Connects to R-01 in [Project 2](../02-azure-grc-risk-assessment).
