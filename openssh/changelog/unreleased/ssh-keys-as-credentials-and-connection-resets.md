---
title: SSH keys as credentials and connection resets
type: change
authors:
  - zedoraps
created: 2026-12-22T09:00:00.000000Z
---

The OpenSSH normalization maps the key of a successful login and recognizes connections that the peer reset:

- The public key that signed in is now in `user.programmatic_credentials`, with the fingerprint as `uid` and the key type as `type`. Refused and partial keys stay in `unmapped`.
- A certificate that only the `Accepted publickey` record names now fills `certificate`.
- `Connection reset by` messages become failed logins, or connection resets when they name no user or a signed-in user.
