---
title: Splunk epoch times
type: bugfix
authors:
  - zedoraps
created: 2026-12-23T17:20:00Z
---

`splunk::ocsf::from_cim` now accepts times as seconds since the epoch, which is how Splunk stores `_time`. Before, such events had no `time`.
