---
title: Accurate MFA details and anonymous disconnects
type: bugfix
authors:
  - zedoraps
created: 2026-12-23T12:00:01Z
---

- The `status_detail` of a login with several methods now names the method that `sshd` finally accepted, such as `Accepted keyboard-interactive/pam` instead of `Accepted publickey`.
- A `Disconnected from` message without a user now becomes a closed connection instead of a login without a user or status.
