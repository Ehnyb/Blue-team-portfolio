# Control Mapping

Scoring: Likelihood (1-5) x Impact (1-5). Ratings: 1-6 Low, 7-12 Medium, 13-19 High, 20-25 Critical.
Framework: NIST CSF 2.0 functions (Govern, Identify, Protect, Detect, Respond, Recover). For plant systems, IEC 62443 zone/conduit thinking guides segmentation.

| Risk | CSF function | Azure / Microsoft control | Non-Azure control |
|------|--------------|---------------------------|-------------------|
| R-01 Ransomware | Protect, Respond | Defender for Endpoint, Defender for Office 365, Conditional Access | Offline backups, awareness training |
| R-02 EOL server | Identify, Protect | Azure Migrate / Azure Files option | Isolate and retire 2012 R2 host |
| R-03 Flat network | Protect | NSG, Azure Firewall (cloud side) | VLANs, firewall allow-list, jump host |
| R-04 Backups | Protect, Recover | Azure Backup, immutable vault, soft delete | Quarterly restore test |
| R-05 No MFA | Protect | Conditional Access, Authenticator number matching, block legacy auth | MFA on VPN |
| R-06 BEC | Protect | Anti-phishing policies, mail flow rules | Call-back verification process |
| R-07 Vendor access | Govern | Privileged access via jump host, Bastion in lab | Vendor approval and logging |
| R-08 Logging | Detect | Log Analytics, Sentinel, Defender XDR | Central syslog |
| R-09 Accounts | Protect | Entra access reviews | Quarterly AD audit (Project 1) |
| R-10 No IR plan | Respond | Incident playbooks | Contact list, insurer hotline |
| R-11 Laptop encryption | Protect | Intune BitLocker policy | - |
| R-12 Azure storage | Protect | Azure Policy, Defender for Storage | Private endpoints |
