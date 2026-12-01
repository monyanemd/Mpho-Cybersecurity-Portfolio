# Lab 6 — Incident Investigation

**Status:** Completed

**Objective:** Investigate incident `INC-2026-11-26-01` from logs and integrity data.

| Area | Work and result |
|---|---|
| Entry | SSH brute force against `guestuser` from 192.168.56.102 (MITRE T1110) |
| Activity | `svc-sync` account logins and access to trader data (T1078) |
| Assessment | Rated Critical; POPIA section 22 notification drafted |
| Records | Incident log, timeline, internal notification and hashed evidence log |

## Limitations

- The AIDE baseline was later found to be out of date (Lab 8), so its change list is noisy and should be read with the other evidence.
- The time of the file change is assessed from the log-on window, not directly recorded.
- Only an excerpt of the AIDE log is published; it records the full file's SHA-256.

## Contents

- [Task 1 Incident Log Start](Task-1-Incident-Log-Start/)
- [Task 2 First Indicator](Task-2-First-Indicator/)
- [Task 3 Source Identification](Task-3-Source-Identification/)
- [Task 4 Nature and MITRE Mapping](Task-4-Nature-and-MITRE-Mapping/)
- [Task 5 Compromised Assets](Task-5-Compromised-Assets/)
- [Task 6 Attacker Timeline](Task-6-Attacker-Timeline/)
- [Task 7 Severity Assessment](Task-7-Severity-Assessment/)
- [Task 8 Impact and POPIA](Task-8-Impact-and-POPIA/)
- [Task 9 Notifications](Task-9-Notifications/)
- [Task 10 Evidence Hashing](Task-10-Evidence-Hashing/)
