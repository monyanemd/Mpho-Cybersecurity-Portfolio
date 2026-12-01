# Lab 5 — Plan for the Worst

**Status:** Completed; the restore test failed and led to a fix

**Objective:** Plan and test recovery of the trader data.

| Area | Work and result |
|---|---|
| Planning | Business impact analysis and disaster recovery plan |
| Backups | Local and remote `rsync` copies, VM export |
| Restore test | **Failed:** both copies were empty because the script synced an unmounted vault with `--delete` |
| Fix | Mount-check guard added and verified; test data recreated as placeholders |
| Plan versions | v1.1 records the fix; v1.2 is a later revision with clearer recovery steps and stated limitations |

## Limitations

- The original test records were not recovered.
- The practical report covers up to v1.1. This setup is not a full 3-2-1 backup design.

## Contents

- [PM03_Lab5_Practical_Report_Mpho_Monyane.pdf](PM03_Lab5_Practical_Report_Mpho_Monyane.pdf)
- [Task 1 Business Impact Analysis](Task-1-Business-Impact-Analysis/)
- [Task 2 Disaster Recovery Plan](Task-2-Disaster-Recovery-Plan/)
- [Task 3 Backup Implementation](Task-3-Backup-Implementation/)
- [Task 4 Disaster Simulation](Task-4-Disaster-Simulation/)
- [Task 5 Restore Execution](Task-5-Restore-Execution/)
- [Task 6 Restore Verification](Task-6-Restore-Verification/)
- [Task 7 Test Evaluation](Task-7-Test-Evaluation/)
- [Task 8 Plan Update](Task-8-Plan-Update/)
