# PM02 Practical Assignment

Risk, vulnerability and security posture assessment of the lab server. Posture before remediation was rated moderate, with no Critical or High findings.

## Remediation
| Change | Evidence shows |
|---|---|
| Telnet | Service stopped and disabled; port 23 no longer listening locally |
| Host firewall | UFW enabled, incoming traffic denied by default |
| `labuser` privileges | Removed from the `sudo` group |

## Known limitations
- Least privilege for `labuser` is **not verified**: it had a separate `NOPASSWD: ALL` rule, and the evidence does not show that rule being removed.
- Figures 1.2 and 4.3 (tool set-up and post-remediation test) are missing.
- Other countermeasures, including the SSH MAC change, are recommendations only.

## Contents
- [Report](Documentation/Practical-Assignment-2-Report.pdf) (cover page with personal details removed)
- [Screenshots](Evidence/)
