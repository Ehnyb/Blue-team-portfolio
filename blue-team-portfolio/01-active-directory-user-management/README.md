# 01 · Cloud-Based Active Directory Setup & User Management

> **Simulated engagement** for fictional *Kudzu Ridge Steel Co.* (Macon, GA). See [engagement scenario](../docs/engagement-scenario.md).

## Objective
Rebuild identity for an 85-person steel fabricator in a cloud lab (Azure), audit the risky legacy account practices, and automate the user lifecycle with least privilege.

## Lab environment
- Azure VNet with two VMs: `DC01` (Windows Server 2022, AD DS + DNS) and `WS01` (Windows 11, domain-joined)
- Domain `kudzuridge.local`
- NSG: RDP allowed only from my IP; AD ports never exposed to the internet

## Design
```
kudzuridge.local
 └─ OU=Corp
     ├─ OU=Office        (Estimating, Engineering, Finance, IT users)
     ├─ OU=Plant         (named shop-floor users, kiosk machines)
     ├─ OU=Admins        (separate admin accounts, e.g. adm-abello)
     ├─ OU=ServiceAccts  (no interactive logon)
     └─ OU=Disabled      (quarantine for leavers)
Security groups: SG-Estimating, SG-Engineering, SG-Finance, SG-IT, SG-Shopfloor
```

## Initial audit of the (simulated) legacy directory
| Check | Finding | Risk |
|-------|---------|------|
| Total enabled accounts | 41 for 85 staff, of which 3 are shared shop logins (`shop1`, `shop2`, `shop3`) | No accountability for actions |
| Stale accounts (no logon 90+ days) | 9 | Unused accounts are easy takeover targets |
| Password never expires | 14 | Long-lived credentials |
| Domain Admins members | 5, including the owner, office manager and the ERP service account | Excess privilege; one phish = full domain |
| Naming | Mixed formats, no department groups | Access reviews impossible |
| Offboarding | None documented | Former staff may retain access |

## Proposed lab remediation
1. Create the OU and group structure above; move users into role-based groups.
2. Replace shared shop logins with named accounts; kiosk machines use restricted profiles.
3. Reduce Domain Admins from 5 to 2 dedicated admin accounts; ERP service account receives only the rights it needs.
4. Disable and quarantine the 9 stale accounts after manager confirmation.
5. Bulk-onboard users with [`New-LabUsers.ps1`](./scripts/New-LabUsers.ps1) from [`users.csv`](./data/users.csv) (12 sample users, fictional).
6. Wrote an offboarding script ([`Disable-LabUser.ps1`](./scripts/Disable-LabUser.ps1)) and an audit script ([`Get-AccountAudit.ps1`](./scripts/Get-AccountAudit.ps1)).
7. GPOs: 14-character minimum password, lockout after 5 failures for 15 minutes, 10-minute screen lock on office machines, 5-minute on plant kiosks.

## Baseline and target state
| Metric | Baseline | Target |
|--------|--------|-------|
| Shared accounts | 3 | 0 |
| Stale enabled accounts | 9 | 0 |
| Domain Admins | 5 | 2 (separate admin accounts) |
| Never-expiring passwords | 14 | 2 (documented service accounts) |
| Offboarding process | none | scripted, checklist-driven |

*Numbers are from the fictional scenario and are the targets this lab demonstrates.*

## Operating procedures
- **Joiner:** HR submits form → add row to CSV → run script → manager confirms group access.
- **Mover:** change group membership, remove old groups the same day.
- **Leaver:** run `Disable-LabUser.ps1` on last day; review mailbox/file access; delete after 90 days.
- **Quarterly access review:** run `Get-AccountAudit.ps1`, managers sign off.

## Lessons learned
- Shared accounts are common in plants, but kiosk-style restricted profiles give accountability without slowing operators.
- The biggest quick win is shrinking Domain Admins and separating admin and daily accounts.
- Hybrid next step: Entra ID Connect and Conditional Access with MFA (see Project 2, R-05).

## Monitor these Windows events
4624/4625 (logons), 4720/4726 (create/delete user), 4728/4732 (group changes), 4740 (lockout).
