---
title: MISP threat level on indicators
type: change
authors:
  - zedoraps
created: 2026-12-02T11:28:24.940443Z
---

MISP events rate only their indicators: the threat level sets `osint.severity_id`, with `Undefined` as Unknown, and the OSINT Inventory Info event itself has an Unknown severity. The analysis state stays in `unmapped.analysis` and sets no status. The owning org and the galaxies stay in `unmapped` as well, and events no longer name a `MISP` process as actor.
