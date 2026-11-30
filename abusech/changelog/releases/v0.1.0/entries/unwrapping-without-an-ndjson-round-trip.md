---
title: Unwrapping without an NDJSON round trip
type: change
authors:
  - zedoraps
prs:
  - 285
created: 2026-11-30T10:17:16.291212Z
---

The `abusech::malwarebazaar::unwrap` and `abusech::threatfox::unwrap` operators no longer print each row as NDJSON and parse it back. Each row still keeps only the fields of its own element, and the events stay the same.
