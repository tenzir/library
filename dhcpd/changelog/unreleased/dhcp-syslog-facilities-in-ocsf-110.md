---
title: DHCP syslog facilities in OCSF 1.10
type: breaking
authors:
  - zedoraps
prs:
  - 307
created: 2026-12-23T09:57:43.520843Z
---

**Syslog facility** — `unmapped.facility` → `metadata.log_facility_id`. Keep using `severity_id` for severity.
