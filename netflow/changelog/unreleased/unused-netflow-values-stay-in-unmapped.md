---
title: Unused NetFlow values stay in unmapped
type: change
authors:
  - zedoraps
created: 2026-12-04T19:40:37.035679Z
---

Flow elements that the OCSF mapping does not pick, such as coarser flow start and end times, the address of the other IP family, unused counters, and an `ip_version` other than 4 or 6, stay under `unmapped` instead of disappearing.
