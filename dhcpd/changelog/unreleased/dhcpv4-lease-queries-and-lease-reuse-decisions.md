---
title: DHCPv4 lease queries and lease reuse decisions
type: feature
authors:
  - tobim
created: 2026-12-23T16:04:08.826495Z
---

`dhcpd::parse` now parses DHCPv4 lease queries and the decisions to reuse a lease, which were parser errors or unsupported lines before:

- `DHCPLEASEQUERY` and the replies `DHCPLEASEACTIVE`, `DHCPLEASEUNKNOWN`, and `DHCPLEASEUNASSIGNED` map to OCSF DHCP Activity with the activity name of the message type. The relay that asks becomes `src_endpoint.ip`, and the queried IP address, client ID, or MAC address, the direction, and the number of associated IP addresses go to `unmapped.lease_query`. A query that DHCPD ignores or does not answer is a Failure with the reason in `status_detail`.
- `reuse_lease:` lines remain OCSF Base Events, now with the reused address, the lease age in seconds, and the threshold in `unmapped.lease`.
