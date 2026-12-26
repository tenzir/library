---
title: Connection duration in Zeek OCSF mappings
type: feature
authors:
  - flying-coyote
created: 2026-12-21T17:48:19.749217Z
---

Network Activity events from `conn.log` now carry the connection duration in `traffic.timespan.duration`, in milliseconds, next to `traffic.start_time` and `traffic.end_time`. Connections without a `duration`, such as unanswered attempts, have no `traffic.timespan`.
