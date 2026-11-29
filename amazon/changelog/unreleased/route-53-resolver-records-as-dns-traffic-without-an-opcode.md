---
title: Route 53 Resolver records as DNS Traffic without an opcode
type: change
authors:
  - zedoraps
created: 2026-11-29T22:43:09.372502Z
---

Route 53 Resolver query log events now get `activity_id` 6 (Traffic) for every record, because each record holds both the query and its response, and no longer set `opcode_id` 0, which the log does not state.
