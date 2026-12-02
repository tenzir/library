---
title: Reliable OpenSSH session joins at VERBOSE
type: bugfix
authors:
  - zedoraps
created: 2026-11-30T11:12:16.923337Z
---

At the `VERBOSE` log level, joining a session's child process records with their login no longer drops records that arrive out of order. When you replay files, the join also works across a minute boundary; in a live stream, such records stay separate events, as before. A reused child process ID more than five minutes later starts a separate session instead of merging into an earlier one.
