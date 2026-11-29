---
title: Umbrella DNS records as DNS Traffic
type: change
authors:
  - zedoraps
created: 2026-11-29T22:17:51.210062Z
---

Umbrella DNS events now get `activity_id` 6 (Traffic) instead of 1 (Query), because each record holds both the query and its response.
