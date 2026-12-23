---
title: Suricata DNS transfers and ICMP in OCSF 1.10
type: breaking
authors:
  - zedoraps
prs:
  - 307
created: 2026-12-23T09:57:52.376271Z
---

**Include `4015` alongside `4003` in DNS filters.** Suricata uses `4015` for transfer requests, replies and NOTIFY events.

| What to update | OCSF 1.9 | OCSF 1.10 |
|---|---|---|
| Transfer zone | `query.hostname` | `dns_zone` |
| Transfer answers | `answers` | `records` |
| Additional transfer data | `query_additional`, `response_additional` | `dns_additional` |
| ICMP type and code | `unmapped.icmp_type`, `unmapped.icmp_code` | `connection_info.icmp_type`, `connection_info.icmp_code` |
| Kerberos RC4 algorithm ID | `99` | `7` |

For RC4 tickets, filter on `authentication_token.encryption_details.algorithm_id`.
