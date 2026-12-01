# Lab 1 — Secure Build

**Status:** Evidence published; mock assessment report in progress

**Objective:** Design and harden an Ubuntu file server (`ubuntu03`) with Kali analyst and attacker VMs on a host-only network.

| Area | Work and result |
|---|---|
| Planning | Asset register, SME security framework, network diagram with defence-in-depth controls |
| Perimeter and endpoint | UFW default deny, ClamAV, automatic updates |
| Data protection | Encrypted gocryptfs vault; role-based users with ACLs; auditd watch |
| Assessment | Lynis hardening index 67 (267 tests, 2 warnings) |
| Fixes | AIDE database, fail2ban jail, ClamAV updater, plaintext copy removed, SSH limited to the lab subnet |
| Secure by design | Checklist for a client web portal (sign-off blank) |

## Limitations

- The Task 8 mock assessment report is not published until it is finished; its screenshots are included.
- Two screenshot names do not match their content: `Lab1_Task8_Lynis_Assessment_Summary.png` shows an AIDE history search, and `Lab1_Task5_Kali_Manual_Update_Routine.png` shows Ubuntu command history.

## Contents

- [Setup and Baseline](Setup-and-Baseline/)
- [Task 1 Asset Register](Task-1-Asset-Register/)
- [Task 2 Security Framework](Task-2-Security-Framework/)
- [Task 3 Network Diagram](Task-3-Network-Diagram/)
- [Task 4 Perimeter UFW](Task-4-Perimeter-UFW/)
- [Task 5 Endpoint Protection](Task-5-Endpoint-Protection/)
- [Task 6 Access Privileges](Task-6-Access-Privileges/)
- [Task 7 Object Auditing](Task-7-Object-Auditing/)
- [Task 8 Mock Assessment](Task-8-Mock-Assessment/)
- [Task 9 Fix Two Weaknesses](Task-9-Fix-Two-Weaknesses/)
- [Task 10 Secure by Design](Task-10-Secure-by-Design/)
