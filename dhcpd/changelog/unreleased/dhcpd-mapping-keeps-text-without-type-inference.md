---
title: DHCPD mapping keeps text without type inference
type: bugfix
authors:
  - zedoraps
created: 2026-12-06T20:36:33.000000Z
---

`dhcpd::parse` no longer infers types, and `dhcpd::ocsf::map` converts times, IP addresses, and lease durations itself, so a structured event yields the same OCSF event whether its reader inferred types or not:

- Client host names such as `0042` or `1.10` and DHCPv6 transaction IDs such as `001234` keep their text.
- A malformed value, such as a client IP address `deadbeef`, keeps its text in `unmapped` under its source field name, for example `unmapped."client.ip"`.
- DHCPv6 packet messages that state the sender's port, such as `Solicit message from fe80::1 port 546, transaction ID 0x001234`, parse, and the port maps to `src_endpoint.port`.
- `dhcpd::ocsf::normalize` also reads the `timestamp` and `content` that `read_syslog` writes for RFC 3164 messages, and maps the record's `hostname` to `device.hostname`.
