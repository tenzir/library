---
title: More OpenSSH messages and OpenSSH for Windows
type: feature
authors:
  - zedoraps
created: 2026-12-23T12:00:00Z
---

`openssh::ocsf::normalize` accepts OpenSSH events from the Windows Event Log and maps more `sshd` messages:

- Refused keys, certificates, and users set the reason in the `status_detail` of the failed login.
- Failed negotiations, port forwards, handshakes, and server starts no longer become Base Events.
- Source penalties and MaxStartups throttling stay Base Events with structured details in `unmapped`.
