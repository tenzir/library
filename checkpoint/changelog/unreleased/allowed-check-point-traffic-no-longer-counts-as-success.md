---
title: Allowed Check Point traffic no longer counts as Success
type: change
authors:
  - zedoraps
created: 2026-11-29T22:21:30.572208Z
---

Check Point activity events with an allowing or modifying action, such as `Accept`, now get `status_id` 0 (Unknown) instead of 1 (Success), because the action is the security decision and a single record does not tell how the connection ended. Denied activities stay Failure.
