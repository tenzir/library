---
title: Corrected OpenSSH OCSF events
type: bugfix
authors:
  - zedoraps
prs:
  - 289
created: 2026-12-05T12:24:30Z
---

The OpenSSH normalization keeps more records and corrects several attributes:

- Aggregation no longer drops a late record of a quiet host, such as a successful login after a failed password; a window closes 2 minutes after its last record.
- At the `VERBOSE` level, session records join their login even out of order, and the `Connection from` record of an invalid-user attempt joins the failed login.
- Every event sets `metadata.correlation_uid` to `<host>:sshd:<pid>`, and `status_detail` uses sshd's wording, such as `Failed password`.
- `severity_id` comes only from the Syslog level, `is_mfa` is set only for a key plus a password, and `auth_type_id` follows the offered login method.
- Events no longer set `metadata.log_provider` to `OpenSSH` or `dst_endpoint.svc_name`.
