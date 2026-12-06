---
title: Umbrella mapping keeps text without type inference
type: bugfix
authors:
  - zedoraps
created: 2026-12-06T16:17:20Z
---

`cisco::umbrella::dns::read` no longer infers types, and `cisco::umbrella::ocsf::map` converts the values that OCSF types itself:

- Domains, identities, rule IDs, and organization IDs keep their text, so a query for `10.0.0.9` or `007` stays a string in `query.hostname`, and IDs keep their leading zeros.
- A structured record maps the same whether its reader inferred types or not.
- A malformed timestamp warns and keeps its text in `unmapped`.
