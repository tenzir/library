---
title: Journald input and more OpenSSH session messages
type: feature
authors:
  - zedoraps
created: 2026-11-26T23:32:56.336741Z
---

The OpenSSH normalization covers more inputs and messages:

- `openssh::ocsf::normalize` accepts journald records as `journalctl -o json` exports them and sets `metadata.log_format` to `journald`.
- `Starting session` records for shells and for sessions with a terminal, such as `shell on pts/0`, join the login and set `session.terminal`.
- `Bad remote protocol version identification` errors become Network Activity Fail events.
