---
title: Correct ZIA web log actions, severities, and methods
type: bugfix
authors:
  - zedoraps
created: 2026-11-29T00:47:57.32254Z
---

ZIA web log events now get correct OCSF action, disposition, severity, activity, and status values:

- `Quarantined` and `Isolated` actions map to valid action IDs, every known action sets `disposition_id`, and other actions become `99` with the source value.
- Capitalized threat severities such as `High` set `severity_id`.
- All OCSF HTTP methods set `activity_id`, and other methods become `99` with the method as `activity_name`.
- Informational responses (1xx) count as Success.
