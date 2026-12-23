---
title: OpenSSH syslog facilities in OCSF 1.10
type: breaking
authors:
  - zedoraps
prs:
  - 307
created: 2026-12-23T09:57:50.014459Z
---

**Syslog facility** — `unmapped.syslog.facility` → `metadata.log_facility_id`. For example, `10` selects `authpriv`.
