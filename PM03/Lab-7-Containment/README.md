# Lab 7 — Containment

**Status:** Completed

**Objective:** Contain the incident while preserving evidence.

| Area | Work and result |
|---|---|
| Isolate and block | Server isolated; attacker address blocked and logged in UFW |
| Preserve and quarantine | Hashed evidence; EICAR test file posing as an invoice moved to quarantine |
| Accounts | `guestuser` and `svc-sync` locked; credential reset; permissions tightened |
| Hardening | Password quality and lockout policy; fail2ban (3 tries, 1-hour ban); Suricata SSH brute-force rule |
| Verification | No new attacker alerts in a 15-minute window |

## Limitations

- A PAM editing error broke authentication during the lab; the report records the fix.
- Lab 7 treats `svc-sync` as an existing account that was compromised, while Lab 8 calls it rogue and deletes it.

## Contents

- [PM03_Lab7_Incident_Report.pdf](PM03_Lab7_Incident_Report.pdf)
- [Task 1 Short Term Containment](Task-1-Short-Term-Containment/)
- [Task 2 Block Source IP](Task-2-Block-Source-IP/)
- [Task 3 Preserve Evidence](Task-3-Preserve-Evidence/)
- [Task 4 Quarantine Malware](Task-4-Quarantine-Malware/)
- [Task 5 Remove Accounts](Task-5-Remove-Accounts/)
- [Task 6 Long Term Containment](Task-6-Long-Term-Containment/)
- [Task 7 Update Protections](Task-7-Update-Protections/)
- [Task 8 Verify Containment](Task-8-Verify-Containment/)
