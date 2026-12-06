---
title: NetFlow outcomes and context in OCSF
type: change
authors:
  - zedoraps
created: 2026-12-02T11:13:33.795817Z
---

NetFlow and IPFIX records carry more of their state into OCSF Network Activity:

- `firewallEvent` sets the activity, and denied flows are Denied Failures.
- A dropped `forwardingStatus` is a Failure with the drop reason in `status_detail`; only ACL drops are Denied. Forwarded flows carry no action and an Unknown status.
- `flowEndReason` marks a Close or Reset, and `biflowDirection` sets `initiator_id`.
- RFC 5103 reverse counters fill `bytes_in` and `packets_in`, and `vlanId` and `postVlanId` fill the VLAN.
- `severity_id` is Unknown, because flow records state no severity.
- Elements that the mapping doesn't use, and zeros for unknown interfaces, VLANs, and AS numbers, stay in `unmapped`.
