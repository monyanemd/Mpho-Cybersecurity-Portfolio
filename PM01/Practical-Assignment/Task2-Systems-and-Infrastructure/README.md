# Task 2 — Systems and Infrastructure

Packet Tracer network (2911 router, 2960 switch, three PCs, access point and wireless laptop) on `192.168.1.0/24`.

## Controls applied
- Enable secret, console and VTY passwords, idle timeouts, password encryption and a login banner
- DHCP pool with the first ten addresses excluded
- WPA2-PSK (AES) wireless
- Switch port security: one sticky MAC address, shutdown on violation

The report also maps five threats to safeguards. One switch setup screenshot also shows mistyped commands (`line vt 0 4`, `service password-encription`).

- [Report](Documentation/Task2_Combined_Report.pdf)
- [Packet Tracer file](Configurations/Task2_Network_Config.pkt)
- [Screenshots](Evidence/)
