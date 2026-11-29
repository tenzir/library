---
title: Unknown severity for UDM entities
type: bugfix
authors:
  - zedoraps
created: 2026-11-29T22:52:41.691598Z
---

OCSF discovery events from UDM entities, including OSINT Inventory Info, now have `severity_id` 0 (Unknown) instead of 1, because UDM entities state no severity.
