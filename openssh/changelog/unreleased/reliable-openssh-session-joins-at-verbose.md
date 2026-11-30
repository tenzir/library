---
title: Reliable OpenSSH session joins at VERBOSE
type: bugfix
authors:
  - zedoraps
created: 2026-11-30T11:12:16.923337Z
---

At the `VERBOSE` log level, a session's child process records now join their login even when they cross a minute boundary or arrive out of order. A reused child process ID more than five minutes later starts a separate session instead of merging into an earlier one.
