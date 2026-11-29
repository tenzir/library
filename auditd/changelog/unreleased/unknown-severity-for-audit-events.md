---
title: Unknown severity for audit events
type: change
authors:
  - zedoraps
prs:
  - 281
created: 2026-11-29T12:00:00.000000Z
---

Audit events now have `severity_id` 0 (Unknown) instead of 1 (Informational), because Linux Audit records state no severity.
