---
title: FortiGate wireless and ICMP details in OCSF 1.10
type: change
authors:
  - zedoraps
prs:
  - 307
created: 2026-12-23T09:57:44.583434Z
---

- **ICMP** — Under `connection_info`, read `icmp_type`, `icmp_code` and `icmp_uid`. FortiGate reports these as `icmptype`, `icmpcode` and `icmpid`.
- **Rogue access points** — Read the SSID, BSSID, channel and signal strength from `evidences[].src_endpoint.wifi`.
- **Syslog** — Filter by `metadata.log_facility_id`. For example, `20` selects `local4`.
- **DNS** — Read the transaction ID from `transaction_id` instead of `query.packet_uid`.
