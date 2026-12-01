# PS04 — Detect and Respond

**Status:** completed.

## Objective
Observe network traffic, detect a scan, enforce firewall policy, raise IDS alerts and contain the source.

## Lab
Kali Linux, Ubuntu and pfSense. Wireshark, Nmap and Suricata (ET Open rules).

## Work and results
- Captured an ICMP/ARP baseline and a TCP SYN port scan.
- Default-deny on the pfSense OPT1 interface with one HTTP allow rule: HTTP passed, ping was blocked.
- Suricata on OPT1 generated alerts for test traffic.
- Contained the scanning host (`192.168.20.100`) with an ordered block rule and confirmed the connection failed.

## Troubleshooting
The pfSense web interface became unreachable after an interface restart. Testing with `curl`, checking interface status and reading the filter log traced it to the interface.

## Contents
- [Incident report](Documentation/PM-01-PS04-Incident-Report.pdf)
- [Screenshots](Evidence/) and [packet captures](Evidence/Packet-Captures/)

Two screenshot names are swapped in meaning: `PS04-T04-pfSense-Allow-Rules.png` shows the login page, and `PS04-T04-pfSense-Default-Deny.png` shows the single allow rule.
