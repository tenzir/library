---
title: Umbrella DNS Blocked action and dispositions
type: change
authors:
  - zedoraps
created: 2026-11-29T22:11:20.703283Z
---

Umbrella DNS events with the documented action `Blocked` now get `action_id` 2 (Denied), `disposition_id` 2 (Blocked), and `status_id` 2 (Failure), like `Denied`. Allowed queries now also get `disposition_id` 1 (Allowed).
