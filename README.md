# Cybersecurity Portfolio: Managed Security Engagement for a Georgia Steel Fabricator

Five cybersecurity projects organized around a **simulated managed-IT engagement** for **Kudzu Ridge Steel Co.**, a fictional 85-person steel fabrication company in Macon, Georgia. See the [engagement scenario](./docs/engagement-scenario.md).

> **Fictional scenario.** Kudzu Ridge Steel Co. is an invented company. Any resemblance to a real business is coincidental, and none of the findings describe a real organization.

**Eniola Omowumi** · B.S. Cybersecurity · CompTIA Security+

## Projects

| # | Project | Project scope | Tools |
|---|---------|---------------------------|-------|
| 1 | [Active Directory Setup & User Management](./01-active-directory-user-management) | Designed a cloud AD environment, documented account risks and scripted onboarding/offboarding | Windows Server, AD DS, PowerShell, Azure |
| 2 | [Azure Risk Assessment & GRC](./02-azure-grc-risk-assessment) | 12-item scored risk register, NIST CSF mapping, 90-day plan, executive summary | Azure, Defender for Cloud (proposed), NIST CSF 2.0 |
| 3 | [Linux Log Analysis & SIEM](./03-linux-log-analysis-siem) | Detected burst, low-and-slow and successful SSH compromise on the customer SFTP server | Python, Bash, Splunk/Elastic queries |
| 4 | [Nmap Scanning & Host Enumeration](./04-nmap-network-scanning) | Illustrated IT/OT host enumeration, network exposure and segmentation validation | Nmap |
| 5 | [Web App Scanning with OWASP ZAP](./05-owasp-zap-appsec) | Documented 12 illustrative portal findings, OWASP Top 10 mappings and fixes | OWASP ZAP, Docker |

## Why a steel manufacturer?

Ransomware poses operational risks for manufacturers: when IT and plant-floor systems (OT) share a network, an office phishing email can stop production. Small fabricators often run legacy servers, flat networks and vendor remote access with a tiny IT budget. That mix is what these projects practice.

## Transparency: what is real and what is simulated

- The company, people, IPs, hostnames and findings are **fictional**. IPs use private ranges or RFC 5737 documentation ranges.
- **Generated and executed locally (real output):** the sample SSH log (`gen_sample_log.py`), the log analyzer results, and the dashboard chart in Project 3.
- **Lab procedures and scripts (execution not evidenced):** PowerShell (Project 1), Nmap commands (Project 4), ZAP commands (Project 5).
- **Illustrative, not captured from live tools:** the Nmap scan files and ZAP findings report demonstrate the analysis workflow; they are not live scan exports. The AD and Azure assessments are scenario-based.

## Skills demonstrated

Identity & access management · GRC and risk scoring · detection engineering · network reconnaissance · OT/IT segmentation · application security triage · security reporting for non-technical owners

## Ethics and scope

Only scan systems you own or have written permission to test. Never commit real credentials, tenant IDs or public IPs.
