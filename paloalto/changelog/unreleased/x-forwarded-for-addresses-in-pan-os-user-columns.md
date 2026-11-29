---
title: X-Forwarded-For addresses in PAN-OS user columns
type: bugfix
authors:
  - zedoraps
created: 2026-11-29T11:38:52.990428Z
---

A user column of the form `x-fwd-for: <address>`, which User-ID writes when it has no user for the client address from an X-Forwarded-For header, no longer becomes a user. The address becomes an intermediate address of the source endpoint, and the original value stays in `unmapped`.
