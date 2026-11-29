---
title: Severity of PostgreSQL server messages in Suricata OCSF mappings
type: change
authors:
  - zedoraps
prs:
  - 272
created: 2026-11-29T22:39:49.118918Z
---

Suricata `pgsql` events with a server error or notice take the severity of the message: `PANIC` becomes Critical, `FATAL` Fatal, `ERROR` Medium, `WARNING` Low, and `NOTICE`, `INFO`, `LOG`, and `DEBUG` Informational. Other `pgsql` events stay Unknown.
