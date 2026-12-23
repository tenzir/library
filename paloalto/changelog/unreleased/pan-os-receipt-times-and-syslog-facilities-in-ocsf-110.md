---
title: PAN-OS receipt times and syslog facilities in OCSF 1.10
type: breaking
authors:
  - zedoraps
prs:
  - 307
created: 2026-12-23T09:57:50.113989Z
---

Update PAN-OS receipt time, syslog and configuration queries.

| What to update | OCSF 1.9 | OCSF 1.10 |
|---|---|---|
| Management plane receipt time | `metadata.logged_time` | `metadata.received_time` |
| Syslog facility | `unmapped.facility` | `metadata.log_facility_id` |
| Configuration client | `actor.app_name` | `actor.application.name` |
