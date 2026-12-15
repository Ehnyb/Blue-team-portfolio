# 04 · Network Scanning & Host Enumeration with Nmap

> **Simulated engagement** for fictional *Kudzu Ridge Steel Co.* The scan files in [`scans/`](./scans) are **illustrative output written in Nmap's format** for a fictional network. The commands are intended for an authorized lab.

> **Authorization:** only scan systems you own or have written permission to test. In a real plant, get written approval, schedule a maintenance window and use gentle scans on OT.

## Objective
Build an asset and exposure map of the client's office and plant networks, identify risky services, and confirm that plant systems are isolated after remediation.

## Network (fictional)
| Zone | Subnet | Hosts |
|------|--------|-------|
| Office/servers | 192.168.50.0/24 | Firewall, DC01, FS01, ERP01, printer, SFTP01 |
| Plant (OT) | 192.168.60.0/24 | CNC-01, crane PLC, plasma HMI |

## Method
| Phase | Command | Purpose |
|-------|---------|---------|
| Discovery | `nmap -sn 192.168.50.0/24 192.168.60.0/24` | Who is alive, and can office reach plant? |
| Services (IT) | `nmap -sV -sC -p- -T4 192.168.50.10-30 -oA scans/02-service-scan` | Ports, versions, default scripts |
| SMB checks | `nmap --script smb-protocols,smb2-security-mode -p445 192.168.50.11` | SMBv1 and signing |
| UDP top ports | `sudo nmap -sU --top-ports 20 192.168.50.20` | SNMP and similar |
| OT (restricted lab scan) | `nmap -sT -T2 -Pn -p 22,80,102,443,445,502,3389,5900,44818 192.168.60.10-12` | Limited port selection; not guaranteed safe on live OT |
| Verify fix | `nmap -sn 192.168.60.0/24` from office | Initial reachability check |

**OT caution:** PLCs and legacy controllers can crash on aggressive scans. Avoid `-A`, `--script vuln` and high-rate scans against plant devices; prefer passive monitoring where possible.

## Findings summary
See [`scans/port-inventory.csv`](./scans/port-inventory.csv).

| # | Finding | Severity | Why it matters at a steel plant |
|---|---------|----------|---------------------------------|
| 1 | Office network can reach all plant devices | Critical | A phished laptop can reach the crane PLC and CNC machines |
| 2 | Modbus/TCP (502) on crane PLC has no authentication | Critical | Anyone on the network can send commands |
| 3 | VNC with no authentication on plasma HMI | Critical | Free remote control of cutting equipment |
| 4 | FS01: Windows Server 2012 R2 with SMBv1 and unsigned SMB | High | Lateral movement and wormable-protocol exposure on unsupported OS |
| 5 | SFTP01 exposes SSH with password login | High | Matches the compromise found in Project 3 |
| 6 | CNC RDP reachable from office | High | Vendor and attacker pathway |
| 7 | SQL Server open to whole LAN | Medium | ERP database should only talk to the app server |
| 8 | Printer SNMP "public" | Medium | Information leak and device takeover |
| 9 | RDP on domain controller | Medium | Expands attack surface of the most critical server |

## Remediation and verification
1. Create a plant VLAN; firewall rules default-deny from office, allow only the jump host and engineering workstation to specific ports.
2. Disable or put the VNC behind the jump host with logging; set a password.
3. Disable SMBv1, require SMB signing, plan the FS01 migration.
4. Keys-only SSH and IP allow-list on SFTP01.
5. Restrict SQL, RDP and SNMP to required sources.
6. Re-scan: [`04-after-segmentation.nmap`](./scans/04-after-segmentation.nmap) illustrates blocked discovery and filtered tested ports from the office; this is not proof of live segmentation.

## Detection tie-in
Scans are noisy: alert on one source touching many ports or hosts in a short time (firewall logs into the SIEM from Project 3).

## Lessons learned
- In manufacturing, the highest-severity findings are usually architecture (flat network), not a single missing patch.
- Safe scanning technique matters as much as the findings.
- Always rescan to prove a fix worked.
