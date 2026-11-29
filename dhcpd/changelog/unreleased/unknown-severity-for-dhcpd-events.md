---
title: Unknown severity for DHCPD events
type: bugfix
authors:
  - zedoraps
created: 2026-11-29T21:33:11.204881Z
---

DHCPD events now get `severity_id` 0 (Unknown) instead of a fixed 1 (Informational), because the message body states no severity.
