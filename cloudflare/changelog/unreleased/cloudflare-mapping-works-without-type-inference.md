---
title: Cloudflare mapping works without type inference
type: bugfix
authors:
  - zedoraps
created: 2026-12-06T20:36:33.000000Z
---

`cloudflare::ocsf::map` and `cloudflare::ocsf::normalize` now convert times, IP addresses, and numbers themselves, so Logpush records yield the same OCSF event whether their reader inferred types or not, and the examples read them without `infer_types=true`:

- RFC 3339 timestamps set `time`, `start_time`, `end_time`, and `duration` also when the reader keeps them as text.
- Host names, paths, and user agents stay text, even when they look like an IP address, a date, or a boolean.
- A malformed value, such as port `https`, keeps its text in `unmapped` under its field name.
- An audit log record without `Raw` maps without a warning and without `http_request`.
