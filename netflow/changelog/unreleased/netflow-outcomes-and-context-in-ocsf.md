---
title: NetFlow outcomes and context in OCSF
type: change
authors:
  - zedoraps
created: 2026-12-02T11:13:33.795817Z
---

NetFlow and IPFIX records carry more of their state into OCSF Network Activity:

- `forwardingStatus` sets the Security Control action and disposition: Forwarded is Allowed, ACL deny is Denied and Blocked, and ACL drop is Denied and Dropped.
- `firewallEvent` sets the activity (Open, Close, Refuse, Traffic), and Flow Denied is Denied and Blocked.
- Denied flows are Failures; other flows have an Unknown status.
- An end-of-flow `flowEndReason` is a Close, or a Reset when the TCP flags contain RST.
- `biflowDirection` sets `initiator_id`, and RFC 5103 reverse counters fill `bytes_in` and `packets_in`.
- `vlanId` and `postVlanId` fill the VLAN when the 802.1Q elements are missing, and uptime offsets give the flow duration even without an export time.
- ICMP type and code, zeros for unknown interfaces, VLANs, and AS numbers, and uptime offsets that give no time stay in `unmapped`.
- `severity_id` is Unknown, because flow records state no severity.
