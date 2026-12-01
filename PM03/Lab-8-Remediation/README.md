# Lab 8 — Remediation

**Status:** Completed with open findings

**Objective:** Remove what the attacker left, fix the root cause and verify.

| Area | Work and result |
|---|---|
| Removal | `svc-sync` and its cron job removed; quarantined file deleted after a hash match |
| Repair | `client1.txt` replaced (original unrecoverable); AIDE re-initialised |
| Root cause | SSH limited to the Windows host, `AllowUsers mpho`, root log-in disabled; password rotated |
| Patching | Ubuntu updated. Kali updated after being deferred; some packages were kept back |
| Verification | ClamAV found no infected files (with scan errors logged); Nmap re-scan; backup hash comparison |

## Limitations

- Backups mirror the live data without versioning and raise no failure alert.
- AIDE has no refresh schedule; reported Apache CVE matches were not assessed.
- The remediation record was written before the Kali upgrade was confirmed.
- The new SSH rule was not live-tested from the Kali analyst VM.
- Large AIDE and ClamAV logs are published as excerpts.

## Contents

- [Task 1 Artefact List](Task-1-Artefact-List/)
- [Task 2 Remove Artefacts](Task-2-Remove-Artefacts/)
- [Task 3 Confirm Removal](Task-3-Confirm-Removal/)
- [Task 4 Repair Data and Settings](Task-4-Repair-Data-and-Settings/)
- [Task 5 Fix Root Cause](Task-5-Fix-Root-Cause/)
- [Task 6 Patch Check](Task-6-Patch-Check/)
- [Task 7 Rescan Vulnerabilities](Task-7-Rescan-Vulnerabilities/)
- [Task 8 Verify Backups](Task-8-Verify-Backups/)
- [Task 9 Remediation Record](Task-9-Remediation-Record/)
