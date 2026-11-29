---
title: Journald input and more OpenSSH session messages
type: feature
authors:
  - zedoraps
created: 2026-11-26T23:32:56.336741Z
---

The OpenSSH normalization covers more inputs and messages:

- `openssh::ocsf::normalize` accepts journald records as `journalctl -o json` exports them. It sets `metadata.log_format` to `JSON`, `metadata.log_provider` to `journald`, and `device.uid` to the machine ID.
- `Starting session` records for shells and for sessions with a terminal, such as `shell on pts/0`, join the login and set `session.terminal`.
- `Bad remote protocol version identification` errors become Network Activity Fail events.
- Older message forms no longer become Base Events: `error: kex_exchange_identification: …`, `Disconnecting: Too many authentication failures for <user>`, `input_userauth_request: invalid user <user>`, and forward requests without an originator.
- A PAM failure with a host name in `rhost` sets `src_endpoint.hostname`.
- `pam_unix(sshd:auth): check pass; user unknown`, `pam_faillock(sshd:auth): User unknown`, and `PAM N more authentication failures` join the failed login.
- `Transferred: sent N, received N bytes` and `Closing connection` become SSH Activity Close with `traffic.bytes_in` and `traffic.bytes_out`.
- `fatal: Write failed: …` becomes Network Activity Reset or Fail.
- A login keeps the failed methods and keys, partial credentials, and a refused certificate (`certificate`) from all of its records.
