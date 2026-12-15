# Engagement Scenario (Fictional)

> The company, people, systems and findings are entirely fictional. Any resemblance to a real business is coincidental.

**Client:** Kudzu Ridge Steel Co., structural steel fabrication, Macon, Georgia (fictional)
**Size:** 85 employees: 22 office (estimating, engineering, finance, admin), 63 plant
**Revenue (assumption):** about $18M per year, roughly $8,700 of revenue per production hour (18,000,000 / 2,080 hours). Used only to size downtime impact.
**Provider:** a small managed IT/security provider (me), hired after a near-miss phishing email that reached the plant manager.

## Client environment
| Area | Reality at kickoff |
|------|--------------------|
| Identity | On-prem AD (`kudzuridge.local`), accounts created ad hoc, shared shop-floor logins |
| Servers | Domain controller (Windows Server 2016), file server on Windows Server 2012 R2 (end of support), ERP and SQL Server |
| Network | Unsegmented office and plant networks: office, servers, CNC machines, crane PLC and HMI can communicate without effective isolation |
| Cloud | Microsoft 365; Azure used for backup storage and a pilot of Entra ID |
| External | Linux SFTP server for customer shop drawings, SSH open to the internet |
| Customer web | Quote request portal for general contractors |
| Vendors | CNC and plasma vendors use remote-support tools to reach machines |
| Backups | Nightly to a NAS and a cloud bucket, never test-restored |
| Budget | No SIEM, no dedicated security staff |

## Business priorities
1. Keep the plant running (downtime is the real cost).
2. Protect customer drawings, bid data and payroll/PII.
3. Satisfy insurer questions and customer security questionnaires.
4. Spend small budgets where they cut the most risk.

## Regulatory notes to confirm with counsel
- Georgia's data breach notification law (O.C.G.A. 10-1-910 et seq.) applies if personal information is exposed.
- If the company ever subcontracts to the Department of Defense, CMMC/NIST SP 800-171 requirements could apply.
- Cyber insurance renewals increasingly require MFA, tested backups and endpoint protection.

## Deliverable map
| Project | Client question it answers |
|---------|----------------------------|
| 1 AD | Who has access to what, and can we onboard/offboard safely? |
| 2 GRC | What are our biggest risks and what do we fix first? |
| 3 Logs/SIEM | Is anyone attacking us, and did they get in? |
| 4 Nmap | What is on our network and what can reach the plant floor? |
| 5 ZAP | Is the customer quote portal safe? |
