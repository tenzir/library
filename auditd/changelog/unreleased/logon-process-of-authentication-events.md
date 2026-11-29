---
title: Logon process of authentication events
type: change
authors:
  - zedoraps
prs:
  - 281
created: 2026-11-29T10:00:00.000000Z
---

Authentication events name the program that validated the credentials and its PID in `logon_process`, so that host and PID join them with the logs of that program, such as OpenSSH:

```tql
logon_process: {name: "sshd", pid: 4120}
```
