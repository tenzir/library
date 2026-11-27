---
title: Syslog adapter for audit records
type: feature
authors:
  - zedoraps
prs:
  - 281
created: 2026-11-27T18:57:02.585215Z
---

The new `auditd::adapters::syslog` operator rebuilds audit records that the audit dispatcher's Syslog plugin forwards, so that they normalize like `audit.log` lines:

```tql
accept_tcp "0.0.0.0:514" {
  read_syslog
}
where app_name in auditd::$syslog_app_names
auditd::adapters::syslog this, line
auditd::ocsf::normalize line
```
