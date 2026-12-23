---
title: Okta identity events in OCSF 1.10
type: breaking
authors:
  - zedoraps
prs:
  - 307
created: 2026-12-23T09:57:47.986644Z
---

**Use User Management (`3007`) for account changes.** Update both `class_uid` and `activity_id` in filters that previously selected `3001`.

| What to update | OCSF 1.9 | OCSF 1.10 |
|---|---|---|
| Delete | `6` | `3` |
| Activate or unsuspend | `2` | `4` |
| Reactivate | `99` | `4` |
| Lock or unlock | `9`, `12` | `6`, `7` |
| Change or reset password | `3`, `4` | `8`, `9` |
| Grant or revoke privileges | `7`, `8` | `14`, `15` |
| Activate or deactivate MFA factor | `10`, `11` | `12`, `13` |
| Profile and email updates | `99` | `2` |
| Reset all MFA factors | `11` | `13` |
| Group members | `user` | `users` (all targets) |
| Source ISP | `src_endpoint.location.isp` | `src_endpoint.isp` |
