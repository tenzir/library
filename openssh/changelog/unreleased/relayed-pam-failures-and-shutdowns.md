---
title: Relayed PAM failures and shutdowns
type: bugfix
authors:
  - zedoraps
created: 2026-12-22T14:01:18Z
---

`openssh::parse` no longer drops PAM authentication failures and server shutdowns whose semicolon a syslog relay replaced with a second space, such as `Received signal 15  terminating.`
