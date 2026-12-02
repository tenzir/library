---
title: DHCP transaction outcomes and severity in OCSF
type: change
authors:
  - zedoraps
created: 2026-12-02T11:13:31.858719Z
---

DHCP Activity events carry the outcome and severity that the source states:

- A DHCPDISCOVER for a network without free leases, a DHCPREQUEST with `wrong network.` or `unknown lease …`, a DHCPRELEASE of a lease the server did not find, and DHCPv6 `Relay-forward` and `DHCPv4-query` messages missing their inner message are Failures, with the reason in `status_detail`.
- A DHCPRELEASE of a found lease is a Success.
- `severity_id` comes from a Syslog `severity` in the record that `dhcpd::ocsf::normalize` reads, such as the one `read_syslog` writes, with the shared syslog table, and is Unknown without one.
