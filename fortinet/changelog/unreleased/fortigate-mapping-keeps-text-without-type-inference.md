---
title: FortiGate mapping keeps text without type inference
type: bugfix
authors:
  - zedoraps
created: 2026-12-06T16:14:38Z
---

`fortinet::fortigate::ocsf::map` now converts times, addresses, and numbers itself, so FortiGate logs map the same way whether you parse them with `parse_kv()` or `parse_kv(infer_types=true)`:

- Times, IP addresses, ports, byte and packet counts, and risk scores get their types, so `time`, endpoints, and traffic no longer go missing without type inference.
- Log IDs keep their leading zero in `metadata.original_event_uid`, such as `0102043008`, and IMSIs, ICCIDs, phone numbers, and user names stay text.
- A malformed number, such as port `http`, warns and keeps its text in `unmapped`.
- The examples parse without type inference.
- VPN logs without local or remote endpoints, such as tunnel statistics, no longer warn or get empty endpoints.
- Web filter categories are Other (99) with the FortiGuard name, since OCSF does not list FortiGuard categories.
