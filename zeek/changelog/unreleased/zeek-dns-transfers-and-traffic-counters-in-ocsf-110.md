---
title: Zeek DNS transfers and traffic counters in OCSF 1.10
type: breaking
authors:
  - zedoraps
prs:
  - 307
created: 2026-12-23T09:57:53.608257Z
---

**Check byte thresholds.** In `conn.log`, `traffic.bytes` now counts IP bytes, including headers. Move TCP and UDP payload thresholds to `traffic.data_bytes`.

| What to update | OCSF 1.9 | OCSF 1.10 |
|---|---|---|
| Total payload | `traffic.bytes` | `traffic.data_bytes` |
| Inbound payload | `traffic.bytes_in` | `traffic.data_bytes_in` |
| Outbound payload | `traffic.bytes_out` | `traffic.data_bytes_out` |
| Inbound IP bytes | `unmapped.resp_ip_bytes` | `traffic.bytes_in` |
| Outbound IP bytes | `unmapped.orig_ip_bytes` | `traffic.bytes_out` |
| AXFR and IXFR class | `4003` | `4015` |
| Transfer zone and records | `query.hostname`, `answers` | `dns_zone`, `records` |
| Transfer timestamps | `query_time`, `response_time` | `start_time`, `end_time` |
| ICMP type | `src_endpoint.port` | `connection_info.icmp_type` |
| ICMP error code | `dst_endpoint.port` | `connection_info.icmp_code` |
| Software identity | `package` | `product` |
| Syslog facility | `unmapped.facility` | `metadata.log_facility_id` |

- **DNS** — Keep `4003` for ordinary DNS. Use `4015` for transfer requests and transactions.
- **ICMP** — For paired messages, the responder port holds the counterpart type. Read it from `unmapped.id.resp_p`.
- **Kerberos** — For RC4, update `authentication_token.encryption_details.algorithm_id` from `99` to `7`.
