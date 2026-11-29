---
title: alphaMountain rating only on indicators
type: change
authors:
  - zedoraps
created: 2026-11-29T22:52:37.691495Z
---

alphaMountain OSINT Inventory Info events now have `severity_id` 0 (Unknown); the score rates only the indicator in `osint.severity_id`, which stays unset without a score instead of 1. A successful lookup no longer sets `status_id` 1, and its API status stays in `unmapped`.
