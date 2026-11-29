---
title: Unknown severity for NetFlow events
type: bugfix
authors:
  - zedoraps
created: 2026-11-29T21:41:57.902309Z
---

NetFlow and IPFIX events now get `severity_id` 0 (Unknown) instead of a fixed 1 (Informational), because flow records state no severity.
