---
title: Unknown severity for Route 53 and VPC Flow events
type: bugfix
authors:
  - zedoraps
created: 2026-11-29T22:52:34.583445Z
---

Route 53 Resolver and VPC Flow Log events now get `severity_id` 0 (Unknown) instead of a fixed 1 (Informational), because the logs state no severity.
