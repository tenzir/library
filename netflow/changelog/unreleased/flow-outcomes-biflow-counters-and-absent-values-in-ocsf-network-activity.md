---
title: Flow outcomes, biflow counters, and absent values in OCSF Network Activity
type: change
authors:
  - zedoraps
created: 2026-11-29T21:41:56.839488Z
---

NetFlow and IPFIX records now carry more of their state into OCSF Network Activity:

- `forwardingStatus` sets the Security Control action and disposition: Forwarded is Allowed, ACL deny and ACL drop are Denied and Blocked.
- `firewallEvent` sets the activity (Open, Close, Refuse, Traffic), and Flow Denied is Denied and Blocked.
- An end-of-flow `flowEndReason` is a Close, or a Reset when the TCP flags contain RST.
- `biflowDirection` sets `initiator_id`, and RFC 5103 reverse counters fill `bytes_in` and `packets_in`.
- `vlanId` and `postVlanId` fill the VLAN when the 802.1Q elements are missing.
- Uptime offsets without an export time still give the flow duration.
- ICMP flows no longer get ports, and a 0 interface, VLAN, or AS number no longer becomes an OCSF value; both stay in `unmapped`.
- Empty objects and post-NAT endpoints equal to the original endpoint are left out.
