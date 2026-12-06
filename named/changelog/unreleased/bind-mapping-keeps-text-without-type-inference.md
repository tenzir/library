---
title: BIND mapping keeps text without type inference
type: bugfix
authors:
  - zedoraps
created: 2026-12-06T20:36:33.000000Z
---

`named::parse` no longer infers types, and `named::ocsf::map` converts times, IP addresses, and ports itself, so a structured event yields the same OCSF event whether its reader inferred types or not:

- Query names such as `007` or `192.0.2.9` stay text in `query.hostname`.
- A malformed value, such as client port `domain`, keeps its text in `unmapped` under its source field name.
- `named::ocsf::normalize` also reads the `timestamp` and `content` that `read_syslog` writes for RFC 3164 messages.
