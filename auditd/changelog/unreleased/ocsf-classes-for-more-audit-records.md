---
title: OCSF classes for more audit records
type: change
authors:
  - zedoraps
prs:
  - 281
created: 2026-11-29T12:30:00.000000Z
---

More Linux Audit records map to OCSF classes instead of Base Events:

- `CRYPTO_SESSION` becomes SSH Activity, Open for `op=start` and Close for `op=destroy`. The two records of a connection, one per direction, combine into one event with the client in `src_endpoint` and the server in `dst_endpoint`.
- `SYSTEM_BOOT`, `SYSTEM_SHUTDOWN`, and `SYSTEM_RUNLEVEL` become Device Power State Activity: Power On, Power Off, and for runlevels Power Off (0), Reboot (6), or Other.
- `MAC_UNLBL_ALLOW` and `MAC_MAP_ADD` become Device Config State Change, Log.
- `USER_ROLE_CHANGE` becomes Authorize Session, Assign Roles, with the SELinux role of the session in `iam_roles`. It no longer joins the combined login.
- AppArmor status messages and the JSON description of `TRUSTED_APP` records become the `message` of their Base Event, and a `TRUSTED_APP` level sets `severity_id`.
