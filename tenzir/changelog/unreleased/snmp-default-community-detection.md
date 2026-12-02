---
title: SNMP default community detection
type: feature
authors:
  - zedoraps
created: 2026-11-29T22:02:19.014024Z
---

The new operator `tenzir::detect::network::snmp_default_community` reports each SNMP request with the default community `public` or `private` as an OCSF Detection Finding:

- Read requests with `public` have the severity Medium (CVE-1999-0517: CISA-ADP CVSS 3.1 5.9; read-only access).
- Set requests, including Zeek sessions with at least one set request, and any request with `private` have the severity High (CVE-1999-0517: NVD CVSS 2.0 7.5; write access possible).

It reads Network Activity from `zeek::ocsf::normalize` and `suricata::ocsf::normalize` in the releases that map Zeek `snmp.log` to Network Activity and keep these two communities visible while masking all others (tenzir/library#271 and #272):

```tql
subscribe "ocsf"
tenzir::detect::network::snmp_default_community
publish "findings"
```
