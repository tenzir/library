---
title: Numeric DNS question types in Zeek
type: bugfix
authors:
  - zedoraps
prs:
  - 306
created: 2026-12-23T09:52:59.333094Z
---

Zeek DNS events retain the numeric question type in `unmapped.qtype` when the log omits `qtype_name`. For example, a private record type of `65280` remains available for analysis.
