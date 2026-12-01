# PS01 — Law to Lockdown

**Status:** completed, with open findings.

## Objective
Assess a Windows 11 Enterprise virtual workstation for a fictional South African SME (Ubuntu Traders), remediate selected CIS controls, and relate them to POPIA section 19.

## Tools
VirtualBox, CIS-CAT Lite, Local Security Policy, Windows Defender Firewall.

## Result
Score moved from **23% (86/371)** to **25% (91/371)**. Five controls were selected:

| Control | Final result |
|---|---|
| Account lockout threshold (1.2.2) | Pass |
| Private profile firewall state (9.2.1) | Fail → Pass |
| Minimum password length (1.1.4) | Fail, open |
| Screen-lock timeout (2.3.7.3) | Fail, open |
| Windows Update (18.10.94.2.1) | Fail, open |

This does not make the workstation CIS or POPIA compliant.

## Contents
- [Practical logbook](Documentation/Ubuntu_Traders_Cybersecurity_Practical_Logbook.pdf)
- [Workstation security policy](Documentation/Ubuntu_Traders_Workstation_Security_Policy.pdf)
- [Advisory memo](Documentation/Ubuntu_Traders_Advisory_Memo.pdf)
- [Screenshots](Evidence/)
