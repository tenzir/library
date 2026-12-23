---
title: ICMP details for NetFlow and IPFIX in OCSF 1.10
type: feature
authors:
  - zedoraps
prs:
  - 307
created: 2026-12-23T09:57:47.37853Z
---

**ICMP and ICMPv6** — Use the same fields for both address families.

| Source fields | OCSF 1.10 |
|---|---|
| `icmp_type_ipv4`, `icmp_type_ipv6` | `connection_info.icmp_type` |
| `icmp_code_ipv4`, `icmp_code_ipv6` | `connection_info.icmp_code` |

Packed values also populate both fields. For example, `2048` becomes type `8` and code `0` (IPv4 echo request).
