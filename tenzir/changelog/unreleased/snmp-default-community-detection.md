---
title: SNMP default community detection
type: feature
authors:
  - zedoraps
created: 2026-11-29T22:02:19.014024Z
---

The new operator `tenzir::detect::network::snmp_default_community` reports SNMP requests with the default community `public` or `private` as OCSF Detection Findings:

- Read requests with `public` are Medium.
- Set requests and any request with `private` are High.
- It reads the Network Activity that `zeek::ocsf::normalize` and `suricata::ocsf::normalize` produce.

```tql
subscribe "ocsf"
tenzir::detect::network::snmp_default_community
publish "findings"
```
