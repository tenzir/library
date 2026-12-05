---
title: Sophos outcomes, classes, and severity in OCSF
type: bugfix
authors:
  - zedoraps
created: 2026-12-05T14:14:52Z
---

Sophos events carry only the outcome and severity that the source states:

- Web control blocks map to Web Resources Activity, Denied and Blocked.
- SIEM detections have the status Unknown, and `severity_id` comes only from named severity levels.
- `customer_id` stays in `unmapped` when a `tenant.id` is present.
