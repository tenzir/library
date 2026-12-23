---
title: Accurate OpenSSH login details
type: bugfix
authors:
  - zedoraps
created: 2026-12-23T12:00:01Z
---

- The `status_detail` of an MFA login names the method that `sshd` finally accepted.
- A disconnect without a user is a closed connection instead of a login.
- PAM failures and shutdowns are parsed when a Syslog relay replaced their semicolon with a space.
