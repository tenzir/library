---
title: ZIA mapping keeps text without type inference
type: bugfix
authors:
  - zedoraps
created: 2026-12-06T20:36:33.000000Z
---

`zscaler::read_kv` no longer infers types, and `zscaler::ocsf::map` converts times, IP addresses, sizes, status codes, and page risk itself, so a record yields the same OCSF event whether its reader inferred types or not:

- User, device, and department names such as `007` or `0042` keep their text.
- A malformed value, such as a status `OK`, keeps its text in `unmapped` under its source field name.
- Events have `device`, `device.owner`, and `actor.user.org` only when NSS states one of their values, and `device.type_id` is 0 (Unknown).
