---
title: Source-stated severities in Zeek OCSF mappings
type: change
authors:
  - zedoraps
prs:
  - 271
created: 2026-11-29T21:43:41.563051Z
---

The Zeek OCSF mappings set `severity_id` only from a level that Zeek states, and Unknown (0) otherwise:

- Events from `reporter.log` take the message level: `Reporter::INFO` becomes Informational, `Reporter::WARNING` Low, and `Reporter::ERROR` Medium.
- Network Activity from `syslog.log` takes the severity of the message: `EMERG`, `ALERT`, and `CRIT` become Critical, `ERR` Medium, `WARNING` Low, and `NOTICE`, `INFO`, and `DEBUG` Informational.
- All other events have the severity Unknown instead of Informational. Failed Kerberos, NTLM, RADIUS, and LDAP logons no longer become Low, and SSH inferences, such as brute force, no longer raise the severity.
