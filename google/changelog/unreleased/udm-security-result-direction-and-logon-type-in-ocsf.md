---
title: UDM security result, direction, and logon type in OCSF
type: change
authors:
  - zedoraps
created: 2026-11-29T22:41:52.940495Z
---

UDM events now carry more of their context into OCSF:

- Outside findings, `securityResult.action` sets the Security Control action and disposition: `ALLOW` is Allowed, `BLOCK` Denied and Blocked, `QUARANTINE` Denied and Quarantined, `ALLOW_WITH_MODIFICATION` Modified, and `CHALLENGE` Other with disposition Challenge.
- A challenged `USER_LOGIN` has `status_id` 99 with the status `CHALLENGE`.
- `network.direction` sets `connection_info.direction_id`.
- A logon type in `extensions.auth.mechanism`, such as `REMOTE_INTERACTIVE`, sets `logon_type_id`.
