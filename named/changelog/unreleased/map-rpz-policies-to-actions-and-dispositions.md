---
title: Map RPZ policies to actions and dispositions
type: change
authors:
  - zedoraps
created: 2026-11-29T00:47:58.552679Z
---

RPZ rewrites now set `action_id` and `disposition_id` from the logged policy, such as Denied and Blocked for `NXDOMAIN`, instead of Other with `rewrite`. Policies that replace or truncate the answer, such as `Local-Data` and `TCP-ONLY`, map to Modified, and disabled policies map to Observed and Logged.
