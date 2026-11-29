---
title: MISP threat level only on indicators
type: change
authors:
  - zedoraps
created: 2026-11-29T22:52:35.678798Z
---

MISP events now rate only their indicators: the threat level sets `osint.severity_id`, `Undefined` (4) is Unknown instead of Informational, and the OSINT Inventory Info event itself has `severity_id` 0 (Unknown). The analysis state no longer sets `status_id` and stays in `unmapped.analysis`.
