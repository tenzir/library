---
title: alphaMountain rating on indicators
type: change
authors:
  - zedoraps
created: 2026-12-02T11:28:27.369589Z
---

alphaMountain OSINT Inventory Info events have an Unknown severity; the score rates only the indicator in `osint.severity_id`, which stays unset without a score. A successful lookup sets no status, and its API status stays in `unmapped`.
