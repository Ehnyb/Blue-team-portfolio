# Executive Summary: Kudzu Ridge Steel Co. (Simulated)

**Prepared by:** Eniola Omowumi · **Audience:** Owner and Controller · **Scope:** office IT, plant network, M365/Azure, customer SFTP and quote portal

## Bottom line
Kudzu Ridge Steel Co. is a typical small fabricator: reliable operations, thin security. The biggest danger is not exotic hacking but a **phishing-led ransomware event spreading to the plant**, because the office, servers and machines share one network and backups have never been test-restored. At about **$8,700 of revenue per production hour** (assumption), a three-day outage would cost roughly **$200,000** in lost output before recovery costs.

## Results
12 risks identified: **1 Critical, 4 High, 6 Medium, 1 Low** (see [risk register](./risk-register.csv)).

## Top priorities
1. **Turn on MFA** for email, VPN and admin accounts (14 days).
2. **Prove backups work:** one immutable copy and a restore test (30 days).
3. **Protect endpoints and email** with EDR and phishing filtering (30 days).
4. **Separate the plant network** from the office with a firewall and a single jump host (60 days).
5. **Replace the unsupported file server** (90 days).

## 90-day roadmap
| Window | Actions | Risks addressed |
|--------|---------|-----------------|
| Days 1-14 | MFA, block legacy auth, lock down Azure storage | R-05, R-12 |
| Days 15-30 | EDR, immutable backups + restore test, call-back policy, account cleanup | R-01, R-04, R-06, R-09 |
| Days 31-60 | OT segmentation, vendor jump host, logging | R-03, R-07, R-08 |
| Days 61-90 | Migrate FS01, IR plan tabletop, laptop encryption | R-02, R-10, R-11 |

## Estimated effort (assumption-based)
Most items use licenses already in Microsoft 365 Business Premium or low-cost tools. The two larger items are segmentation hardware and the server migration.

## Residual risk
After the plan, expected ratings: ransomware drops from Critical to Medium; no High risks remain open.

## Compliance notes
Confirm obligations under Georgia's breach notification law with counsel, and check insurer requirements (MFA, backups, EDR) before renewal.
