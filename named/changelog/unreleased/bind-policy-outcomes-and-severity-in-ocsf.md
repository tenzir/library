---
title: BIND policy outcomes and severity in OCSF
type: change
authors:
  - zedoraps
created: 2026-12-02T11:13:30.686493Z
---

BIND DNS events carry the outcome and severity that the source states:

- RPZ rewrites set `action_id` and `disposition_id` from the logged policy, such as Denied and Blocked for `NXDOMAIN` or Modified for `CNAME`.
- Queries that a policy or an ACL blocks are Failures.
- `severity_id` and `metadata.log_level` come from the Syslog `severity` of the record, such as the one `read_syslog` writes; without one, the severity is Unknown.
