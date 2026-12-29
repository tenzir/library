---
title: SSH keys as credentials and connection resets
type: change
authors:
  - zedoraps
created: 2026-12-22T09:00:00.000000Z
---

- The public key of a successful login is now in `user.programmatic_credentials`, and its certificate in `certificate`.
- `Connection reset by` messages become failed logins or connection resets.
