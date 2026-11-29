---
title: DHCPD severity from the Syslog carrier
type: change
authors:
  - zedoraps
created: 2026-11-29T23:22:11.149136Z
---

`dhcpd::ocsf::normalize` now takes `severity_id` from a Syslog `severity` in the input record, such as the one `read_syslog` writes, with the shared syslog table: emergency, alert, and critical are Critical, error Medium, warning Low, and notice, informational, and debug Informational. Without it, `severity_id` stays 0 (Unknown).
