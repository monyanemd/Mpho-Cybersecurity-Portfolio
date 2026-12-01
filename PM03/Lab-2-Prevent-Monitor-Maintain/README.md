# Lab 2 — Prevent, Monitor, Maintain

**Status:** Completed (11 tasks)

**Objective:** Add central monitoring, patching, vulnerability scanning and backup checks to the server.

| Area | Work and result |
|---|---|
| Central logging | rsyslog over TCP 514 to the Kali analyst VM |
| Detection | auditd on commands and account files; AIDE integrity checks; Suricata (432 alerts) |
| Patching and scanning | Update records; Nmap vulnerability scans before and after remediation |
| Remediation | SSH `MaxAuthTries` 6 to 3, `X11Forwarding` off, available updates applied |
| Health | Lynis index 70 (Ubuntu) and 60 (Kali); performance baseline; weekly status report |

## Limitations

- The re-scan results did not change: CVEs are matched on the version banner and were not individually verified.
- 5 phased updates were still held back when the remediation note was written.
- The backup check **failed**: there was no backup job for the sensitive data folder. Lab 5 addresses backups.
- Full Lynis `.log` files are left out for size; the report `.dat` files are included.

## Contents

- [PM-03_Lab2_Practical_Report_Mpho_Monyane.pdf](PM-03_Lab2_Practical_Report_Mpho_Monyane.pdf)
- [Task 1 Central Logging](Task-1-Central-Logging/)
- [Task 2 Auditd](Task-2-Auditd/)
- [Task 3 Suricata](Task-3-Suricata/)
- [Task 4 AIDE](Task-4-AIDE/)
- [Task 5 Patch Management](Task-5-Patch-Management/)
- [Task 6 Vulnerability Scan](Task-6-Vulnerability-Scan/)
- [Task 7 Remediation](Task-7-Remediation/)
- [Task 8 Lynis](Task-8-Lynis/)
- [Task 9 Backup Check](Task-9-Backup-Check/)
- [Task 10 Performance Baseline](Task-10-Performance-Baseline/)
- [Task 11 Security Report](Task-11-Security-Report/)
