---
title: BIND zone transfers in OCSF 1.10
type: breaking
authors:
  - zedoraps
prs:
  - 307
created: 2026-12-23T09:57:47.085122Z
---

**Include class `4015` in DNS searches.** BIND uses DNS Zone Transfer Activity for AXFR and IXFR requests and completed inbound transfers. Ordinary DNS stays in `4003`.

| What to update | OCSF 1.9 | OCSF 1.10 |
|---|---|---|
| Transfer requests | `4003` | `4015` |
| Completed inbound transfers | Base Event (`0`) | `4015` |
| Transfer zone | `query.hostname` | `dns_zone` |
| Transfer request type | `query.type` | `transfer_type_id` (`1` for AXFR, `2` for IXFR) |
| Transfer answers | `answers` | `records` |
| Syslog facility | `unmapped.facility` | `metadata.log_facility_id` |

Read the record count from `num_records` and the serial from `soa.sequence_number`. Elapsed seconds stay in `unmapped.transfer.seconds`.
