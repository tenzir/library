---
title: Unknown severity for BIND events
type: bugfix
authors:
  - zedoraps
created: 2026-11-29T21:25:57.3633Z
---

BIND events now get `severity_id` 0 (Unknown) instead of a fixed 1 (Informational), because the message body states no severity.
