---
title: SNMP default community detection
type: feature
authors:
  - zedoraps
created: 2026-11-29T22:02:19.014024Z
---

The new operator `tenzir::detect::network::snmp_default_community` reports each SNMP request with the default community `public` or `private` as an OCSF Detection Finding with the severity Medium of CVE-1999-0517. It reads Network Activity from `zeek::ocsf::normalize` and `suricata::ocsf::normalize`, which keep these two communities visible and mask all others:

```tql
subscribe "ocsf"
tenzir::detect::network::snmp_default_community
publish "findings"
```
