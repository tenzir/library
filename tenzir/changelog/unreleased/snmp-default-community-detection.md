---
title: SNMP default community detection
type: feature
authors:
  - zedoraps
created: 2026-11-29T22:02:19.014024Z
---

The new operator `tenzir::detect::network::snmp_default_community` reports each SNMP request with the default community `public` or `private` as an OCSF Detection Finding:

- Read requests with `public` have the severity Medium, the CVSS 3.1 base severity of CVE-1999-0517.
- Set requests, including Zeek sessions with at least one set request, and any request with `private` have the severity High.

It reads Network Activity from `zeek::ocsf::normalize` and `suricata::ocsf::normalize`, which keep these two communities visible and mask all others:

```tql
subscribe "ocsf"
tenzir::detect::network::snmp_default_community
publish "findings"
```
