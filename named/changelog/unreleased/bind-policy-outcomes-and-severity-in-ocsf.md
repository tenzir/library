---
title: BIND policy outcomes and severity in OCSF
type: change
authors:
  - zedoraps
created: 2026-12-02T11:13:30.686493Z
---

BIND DNS events carry the outcome and severity that the source states:

- RPZ rewrites set `action_id` and `disposition_id` from the logged policy, such as Denied and Blocked for `NXDOMAIN` or Modified for `CNAME`. A logged CNAME target becomes a CNAME record in `answers` instead of part of the RPZ zone.
- Queries that a policy or an ACL blocks are Failures.
- `severity_id` and `metadata.log_level` come from the BIND severity word that `print-severity yes` writes, such as `info: `, or else from the Syslog `severity` of the record, such as the one `read_syslog` writes; without either, the severity is Unknown. Lines with the severity word no longer fall through to Base Events.
