---
title: OpenSSH metadata, classes, and status details
type: change
authors:
  - zedoraps
created: 2026-11-27T16:02:49.177967Z
---

The OpenSSH normalization changes some metadata and classes:

- Events no longer set `metadata.log_provider` to `OpenSSH`, which `metadata.product` already names. Syslog records carry no log provider.
- A `Connection from` record without a login attempt becomes SSH Activity Open instead of a Base Event.
- A session's disconnect records (`Received disconnect`, `Disconnected from user`) become SSH Activity Close with the user in `actor.user`. The PAM `session closed` record remains the session's only Authentication Logoff.
- MaxStartups drops become Network Activity Refuse, like PerSourcePenalties drops.
- `dst_endpoint.svc_name` is no longer set.
- Every event sets `metadata.correlation_uid` to `<host>:sshd:<pid>`. Authentication keeps the daemon's process ID in `logon_process.pid`, all other classes in `unmapped.process_id`. `session.uid` is no longer derived from host and process; the session number stays in `unmapped.session.session_id`.
- `status_detail` uses sshd's wording, such as `Invalid user`, `Failed password`, or `Accepted publickey`, instead of internal names such as `invalid_user`.
- SSH Activity for a connection without a verdict sets `auth_type_id` from the login method the client offered, such as `publickey` or `keyboard-interactive`.
- `severity_id` comes only from the Syslog level, through the library's shared level table: emergency, alert, and critical become Critical, error Medium, warning Low, and notice, informational, and debug Informational. Records without a level, such as RFC 3164 lines without a priority or structured input, get Unknown instead of Informational.
- `is_mfa` is set only to `true`, for a key plus a password or keyboard-interactive login. A single method leaves it unset, because PAM can run a second factor inside it.
- Authentication sets `logon_process` only when the record has a process ID.
