# 02 · Cloud Security Risk Assessment & GRC Simulation (Azure)

> **Simulated engagement** for fictional *Kudzu Ridge Steel Co.*, an 85-person steel fabricator in Macon, Georgia. See [engagement scenario](../docs/engagement-scenario.md).

## Objective
Run a GRC-style assessment: inventory assets, identify and score risks, map to NIST CSF 2.0 and Microsoft controls, and deliver a prioritized plan the owner can act on.

## Research behind the risk model
Industry reporting points the same way for small manufacturers: ransomware is the leading operational threat, attackers exploit the IT/OT boundary when networks are flat, legacy OT and unsupported systems linger for years, and small firms underinvest because they assume they are too small to target. These themes shaped likelihood and impact scores. (Sources reviewed: NIST MEP guidance for manufacturers, Huntress, Sophos via TechTarget, Protiviti and Aon manufacturing cyber reports, 2025-2026.)

## Method
1. **Scope and inventory** → [asset-inventory.md](./docs/asset-inventory.md)
2. **Identify risks** from simulated interviews, configuration review and the technical projects (01, 03, 04, 05)
3. **Score** Likelihood x Impact (1-5 each). Ratings: Low 1-6, Medium 7-12, High 13-19, Critical 20-25
4. **Map controls** → [control-mapping.md](./docs/control-mapping.md)
5. **Treat and schedule** → [risk-register.csv](./docs/risk-register.csv)
6. **Report** → [executive-summary.md](./docs/executive-summary.md)

## Results
| Rating | Count | Risks |
|--------|-------|-------|
| Critical | 1 | R-01 ransomware via phishing |
| High | 4 | R-02 EOL file server, R-03 flat IT/OT network, R-04 untested backups, R-05 no MFA |
| Medium | 6 | R-06 BEC, R-07 vendor access, R-08 no logging, R-09 accounts, R-10 no IR plan, R-12 Azure storage |
| Low | 1 | R-11 laptop encryption |

## How findings from other projects feed the register
| Source | Evidence | Risk |
|--------|----------|------|
| Project 1 | 5 Domain Admins, shared shop logins | R-09 |
| Project 3 | 22 failed SSH logins then a successful login indicating possible service account compromise | R-05, R-08 |
| Project 4 | Crane PLC Modbus reachable from office VLAN; EOL file server with SMBv1 | R-02, R-03 |
| Project 5 | Quote portal with injection and missing security headers | R-01 (entry vector), see portal findings |

## Proposed Azure validation checks
- Defender for Cloud Secure Score and recommendations
- Azure Policy compliance
- Entra ID: MFA registration report, privileged roles, Conditional Access
- Storage account network and public access settings

## Lessons learned
- Translate technical findings into hours of downtime and dollars; owners respond to that, not CVSS.
- Sequence fixes by risk reduced per dollar: MFA and backups first.
- In manufacturing, never "just patch": coordinate with production and vendors, and segment instead where patching is not possible.
