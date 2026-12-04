---
title: Operators keep their types on Tenzir 7
type: bugfix
authors:
  - zedoraps
prs:
  - 288
created: 2026-12-04T17:05:40.000000Z
---

Tenzir 7 parsers keep values as strings by default and no longer accept `raw=true`. The operators now pass `infer_types=true` where they relied on inferred types, and drop `raw=true` where they kept strings, so their output stays the same.
