# PS01 — Cybersecurity Toolset

**Status:** completed.

## Work and results
- Confirmed isolation: no internet route, target reachable.
- Nmap found the target with SSH (OpenSSH 10.2p1) on 22/tcp and Apache 2.4.66 on 80/tcp.
- Captured ICMP, ARP and HTTP traffic in Wireshark.
- Greenbone/OpenVAS showed three Low findings: TCP timestamps, weak SSH MAC algorithms and ICMP timestamp replies (CVE-1999-0524).

## Contents
- [Practical report](Documentation/PM02-PS01_Student_Report_Mpho_Monyane.pdf)
- [Scan report](Documentation/PM02-PS01_Greenbone_Vulnerability_Scan_Report.pdf)
- [Screenshots](Evidence/) and [packet capture](Evidence/Packet-Captures/)
