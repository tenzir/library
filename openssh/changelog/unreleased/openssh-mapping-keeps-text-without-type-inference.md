---
title: OpenSSH mapping keeps text without type inference
type: bugfix
authors:
  - zedoraps
created: 2026-12-06T10:34:59Z
---

The OpenSSH operators no longer infer types, and `openssh::ocsf::map` converts times, addresses, and numbers itself:

- User names such as `0000`, `007`, and `1.10` keep their text in `user.name` instead of becoming `0`, `7`, and `1.1`.
- A structured event yields the same OCSF event whether its reader inferred types or not: times, IP addresses, ports, and counts get their types, and host names, user IDs, and other text stay strings.
- An address that holds a host name sets `src_endpoint.hostname`, and a `-` placeholder sets nothing.
- A malformed time, port, or count, such as port `ssh`, warns and keeps its text in `unmapped` under its source field name, for example `unmapped."source.port"`.
