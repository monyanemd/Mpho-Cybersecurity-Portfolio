# PS03 — Secure Small Network

**Status:** completed; the printer is simulated.

## Objective
Build a small network, secure its wireless access, and apply least-privilege file and printer permissions.

## Design
Cisco Packet Tracer 9.0.0: 1941 router, 2960 switch, WRT300N access point, two PCs, a laptop and a printer on `192.168.10.0/24`. Router and printer use static addresses; clients use DHCP. Wireless uses WPA2-Personal (AES), and the access point admin password was changed.

## Least privilege (Windows)
Separate read/write and read-only users and groups on `C:\SharedData`, set through NTFS (`icacls`) and SMB share permissions. Printing was restricted to the read/write group and removed from `Everyone`.

## Troubleshooting
- Laptop wireless needed a WPC300N adapter module.
- Clearing inheritance removed the SYSTEM and Administrators entries.
- A disabled virtual network adapter blocked SMB.
- The test print to the simulated printer showed an error.

## Contents
- [Combined report](Documentation/PM-01-PS03_Combined_Report_Tasks1-9.pdf)
- [Build report and permissions matrix](Documentation/Build_Report_and_Permissions_Matrix.pdf)
- [Printer report](Documentation/PM-01-PS03_Task9_Printer_Report.pdf)
- [Packet Tracer file](Configurations/PS03-Secure-Small-Network.pkt)
- Evidence: [network](Evidence/Network/), [least privilege](Evidence/Least-Privilege/), [printer](Evidence/Printer/)
