# Asset Inventory (Fictional: Kudzu Ridge Steel Co.)

| Asset | Type | Business function | Data / impact | Criticality |
|-------|------|-------------------|---------------|-------------|
| DC01 | Windows Server 2016 | Active Directory, DNS | Identity for everyone | Critical |
| FS01 | Windows Server 2012 R2 | Shop drawings, bids, HR share | Confidential, EOL OS | High |
| ERP01 | Server + SQL Server | Orders, inventory, scheduling, billing | Financial, production | Critical |
| SFTP01 | Ubuntu Linux (internet-facing) | Customer drawing exchange | Customer IP | High |
| Quote portal | Web app | Contractor quote requests | Contact + project data | Medium |
| Microsoft 365 / Entra ID | SaaS | Email, Teams, SharePoint | Business and PII | Critical |
| Azure Storage account | Cloud | Offsite backups | Copy of all data | High |
| CNC-01 / Plasma HMI | OT | Cutting and fabrication | Production uptime | Critical |
| Crane PLC | OT | Material handling | Safety and uptime | Critical |
| Backup NAS | Storage | Nightly backups | Recovery capability | Critical |
| Office laptops (22) | Endpoints | Estimating, engineering | Bid data | Medium |
