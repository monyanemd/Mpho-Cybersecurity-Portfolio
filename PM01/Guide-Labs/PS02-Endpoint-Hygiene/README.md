# PS02 — Endpoint Hygiene

**Status:** completed.

## Objective
Check, configure, test and record core security controls on a single Windows 11 Enterprise evaluation VM.

## Work and results
| Area | Result |
|---|---|
| Inventory | Confirmed with System Information, PowerShell and `ipconfig /all` |
| Hardening | Updates current, Defender real-time protection on, screen lock cut from 10 to 5 minutes, BitLocker enabled on C: |
| MFA | Written plan for three account categories (design only) |
| Phishing triage | Three supplied emails assessed as suspicious from sender and content; link destinations not verified; email screenshots not published |
| EICAR test | Download blocked and logged by Edge and Defender; file never executed |
| Malware removal (simulated) | Full scan of 748,788 files found no remaining threats |
| Backup and restore | Practised on a small sample folder, backed up on the same machine |
| Incident report | Written for the EICAR detection |

## Contents
- [Lab book](Documentation/PM-01-PS02-Lab-Book---Endpoint-Hygiene.pdf)
- [Defender test](Documentation/PS02_Microsoft_Defender_Endpoint_Protection_Test.pdf)
- [Screenshots](Evidence/) (some are later recaptures, dated after the lab book)
