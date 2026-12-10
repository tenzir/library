---
title: CIM translations convert their values
type: bugfix
authors:
  - zedoraps
created: 2026-12-06T16:33:33Z
---

`splunk::cim::from_ocsf` and `splunk::ocsf::from_cim` convert the values they need as types themselves, so events read from JSON without type inference translate completely:

- OCSF times, as RFC 3339 text or epoch milliseconds, and IP addresses become `_time`, `src_ip`, `dest_ip`, and the other typed CIM fields.
- CIM records as Splunk exports them, with every value as text, get typed OCSF times, IP addresses, ports, counts, and durations; a `src` host name in API, database, and file hosting records sets `src_endpoint.hostname`.
- A malformed CIM time or number warns and keeps its text in `unmapped`.
