---
title: BIND policy outcomes and severity in OCSF
type: change
authors:
  - zedoraps
created: 2026-12-02T11:13:30.686493Z
---

BIND DNS events carry the outcome and severity that the source states:

- RPZ rewrites set `action_id` and `disposition_id` from the logged policy: `PASSTHRU` is Allowed, `NXDOMAIN` and `NODATA` are Denied and Blocked, `DROP` is Denied and Dropped, `Local-Data`, `CNAME`, and `TCP-ONLY` are Modified, other policies are Other with the policy name, and disabled policies are Observed and Logged.
- Queries that a policy or an ACL blocks are Failures.
- `severity_id` comes from a Syslog `severity` in the record that `named::ocsf::normalize` reads, such as the one `read_syslog` writes, with the shared syslog table, and is Unknown without one.
