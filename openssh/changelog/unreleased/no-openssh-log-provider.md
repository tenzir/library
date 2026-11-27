---
title: OpenSSH log provider, connections, and logoffs
type: change
authors:
  - zedoraps
created: 2026-11-27T16:02:49.177967Z
---

The OpenSSH normalization changes some metadata and classes:

- Events no longer set `metadata.log_provider` to `OpenSSH`, which `metadata.product` already names. Syslog records carry no log provider.
- A `Connection from` record without a login attempt becomes SSH Activity Open instead of a Base Event.
- A session's disconnect records (`Received disconnect`, `Disconnected from user`) become SSH Activity Close with the user in `actor.user` and the session process in `actor.process`. The PAM `session closed` record remains the session's only Authentication Logoff.
