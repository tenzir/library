---
title: OpenSSH log provider and connection classes
type: change
authors:
  - zedoraps
created: 2026-11-27T16:02:49.177967Z
---

The OpenSSH normalization changes some metadata and classes:

- Events no longer set `metadata.log_provider` to `OpenSSH`, which `metadata.product` already names. Syslog records carry no log provider.
- A `Connection from` record without a login attempt becomes SSH Activity Open instead of a Base Event.
