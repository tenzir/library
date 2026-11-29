---
title: Outcomes of DNS queries and directory audits
type: bugfix
authors:
  - zedoraps
created: 2026-11-29T00:58:43.372374Z
---

DNS queries and directory audits no longer report Failure for outcomes the source does not state:

- DNS-Client 3008 and Sysmon 22 map the DNS response code of `QueryStatus` to `rcode_id` and `rcode`. A timeout or a missing status is Unknown instead of Failure.
- Entra ID directory audits without a result or with `unknownFutureValue` are Unknown instead of Failure.
