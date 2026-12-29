---
title: More Windows events in fitting OCSF classes
type: feature
authors:
  - zedoraps
prs:
  - 273
created: 2026-12-05T12:24:57Z
---

More Windows events map to fitting OCSF classes instead of Base Event or Application Lifecycle:

- Windows Filtering Platform connections, drops, listens, and binds to Network Activity.
- Remote Desktop Services logons, logoffs, disconnects, and reconnects to Authentication and RDP Activity.
- Service Control Manager events to Windows Service Activity.
- AppLocker and App Control decisions by rule collection to Process, Module, and Script Activity, with the decision in `action_id` and `disposition_id`.
- Microsoft Defender Antivirus scans to Scan Activity, BITS transfers to HTTP Activity, and DNS client queries and responses to DNS Activity.
- Failed task launches to Scheduled Job Activity; scheduled task events report each Exec action in `job.job_actions`.
