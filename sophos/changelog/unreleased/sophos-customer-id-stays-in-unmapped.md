---
title: Sophos customer ID stays in unmapped
type: change
authors:
  - zedoraps
created: 2026-12-04T19:13:08.329783Z
---

When a Sophos event has both `tenant.id` and `customer_id`, the OCSF mapping now keeps `customer_id` in `unmapped` instead of dropping it.
