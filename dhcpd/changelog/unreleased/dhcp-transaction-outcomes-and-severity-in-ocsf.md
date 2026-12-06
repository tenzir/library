---
title: DHCP transaction outcomes and severity in OCSF
type: change
authors:
  - zedoraps
created: 2026-12-02T11:13:31.858719Z
---

DHCP Activity events carry the outcome and severity that the source states:

- DHCPDISCOVERs without free leases, refused DHCPREQUESTs, releases of unknown leases, and DHCPv6 relay or DHCPv4-query messages without an inner message are Failures with the reason in `status_detail`.
- A DHCPRELEASE of a found lease is a Success.
- `severity_id` and `metadata.log_level` come from the Syslog `severity` of the record, such as the one `read_syslog` writes; without one, the severity is Unknown.
