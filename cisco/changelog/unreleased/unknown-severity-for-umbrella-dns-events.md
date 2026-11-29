---
title: Unknown severity for Umbrella DNS events
type: bugfix
authors:
  - zedoraps
created: 2026-11-29T22:19:43.367608Z
---

Umbrella DNS events now get `severity_id` 0 (Unknown) instead of a fixed 1 (Informational), because the DNS log states no severity.
