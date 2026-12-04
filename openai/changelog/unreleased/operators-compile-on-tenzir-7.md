---
title: Operators compile on Tenzir 7
type: bugfix
authors:
  - zedoraps
prs:
  - 288
created: 2026-12-04T19:30:34.000000Z
---

Tenzir 7 rejects `move` in a conditional branch that may be skipped. The operators now read such fields without `move` and drop them afterwards, so their output stays the same.
