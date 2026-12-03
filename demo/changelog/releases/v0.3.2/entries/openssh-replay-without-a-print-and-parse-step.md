---
title: OpenSSH replay without a print-and-parse step
type: change
authors:
  - zedoraps
prs:
  - 285
created: 2026-11-30T10:17:15.897711Z
---

The `demo::openssh` feed now parses each replayed record with `parse_syslog` instead of printing it as a line and reading it back with `read_syslog`. The events stay the same.
