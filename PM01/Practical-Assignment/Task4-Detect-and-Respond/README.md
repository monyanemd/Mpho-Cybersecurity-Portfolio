# Task 4 — Detect and Respond

Extends [PS04](../../Guide-Labs/PS04-Detect-and-Respond/README.md) with remote access, vulnerability scanning and a formal incident report.

## Added work
- OpenVPN remote access on pfSense (`10.8.0.0/24`, UDP 1194): the Kali client connected and reached Ubuntu with no packet loss.
- `nmap -sV --script vuln` against Ubuntu: OpenSSH 10.2p1 and Apache 2.4.66 found; the XSS and CSRF scripts reported nothing.

## Known limitations
- The VPN server screenshot lists WAN, while the client connected through OPT1.
- The VPN allow rule is broader than its description: the port is not restricted to 1194.
- No tunnel-interface capture proves the test ping crossed the VPN.

## Contents
- [Report](Documentation/Task4_Detect_and_Respond.pdf)
- [Screenshots](Evidence/)
- [Packet captures](../../Guide-Labs/PS04-Detect-and-Respond/Evidence/Packet-Captures/) (shared with PS04)
