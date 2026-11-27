---
title: No OpenSSH log provider
type: change
authors:
  - zedoraps
created: 2026-11-27T16:02:49.177967Z
---

OpenSSH events no longer set `metadata.log_provider` to `OpenSSH`, which `metadata.product` already names. Syslog records carry no log provider.
