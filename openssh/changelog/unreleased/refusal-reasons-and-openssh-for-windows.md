---
title: Refusal reasons and OpenSSH for Windows
type: feature
authors:
  - zedoraps
created: 2026-12-23T12:00:00Z
---

`openssh::ocsf::normalize` now accepts OpenSSH events from the Windows Event Log and maps more `sshd` messages:

- A failed login names why `sshd` refused the key, certificate, or user in `status_detail`, such as `refusing previously-used RSA key` or `not allowed because not listed in AllowUsers`.
- A server that cannot listen on its port becomes a failed Application Lifecycle start.
- Base Events for source penalties and MaxStartups throttling carry the penalized source, duration, reason, and number of dropped connections in `unmapped`.
- A certificate accepted through an `authorized_keys` file fills `certificate`.
