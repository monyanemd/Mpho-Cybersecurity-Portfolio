# Lab 3 — Spot the Warning Signs

**Status:** In progress (Task 2 not done)

**Objective:** Learn what normal looks like, then detect and respond to an SSH brute-force attempt.

| Area | Work and result |
|---|---|
| Research | Attack research brief, normal conditions, ten breach symptoms |
| Anomaly detection | Isolation Forest (Python) on 20 SSH log-on events |
| Detection | Hydra brute-force run seen in the authentication log and Suricata; no password guessed |
| Response | Fail2ban banned the attacker VM and released it after 10 minutes |
| Follow-up | Alert review and a staff guide on suspicious activity |

## Limitations

- The anomaly model used a very small single-user data set and under-weighted repeated failures.

## Contents

- [Task 1 Attack Research](Task-1-Attack-Research/)
- [Task 3 Normal Conditions](Task-3-Normal-Conditions/)
- [Task 4 Breach Symptoms](Task-4-Breach-Symptoms/)
- [Task 5 Anomaly Detection](Task-5-Anomaly-Detection/)
- [Task 6 Brute Force Detection](Task-6-Brute-Force-Detection/)
- [Task 7 Fail2ban Block](Task-7-Fail2ban-Block/)
- [Task 8 Alert Review](Task-8-Alert-Review/)
- [Task 9 Staff Awareness](Task-9-Staff-Awareness/)
