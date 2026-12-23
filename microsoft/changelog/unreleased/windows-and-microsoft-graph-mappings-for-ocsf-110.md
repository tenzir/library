---
title: Windows and Microsoft Graph mappings for OCSF 1.10
type: breaking
authors:
  - zedoraps
prs:
  - 307
created: 2026-12-23T09:57:46.398475Z
---

**Update Graph and Windows queries.** Graph user audits now use User Management (`3007`). Filter `activity_id` by update (`2`), deletion (`3`), enablement (`4`), password change (`8`) or reset (`9`).

| What to update | OCSF 1.9 | OCSF 1.10 |
|---|---|---|
| Graph user audits | `3001` | `3007` |
| Graph group members | `user` | `users` (all targets) |
| Application name | `actor.app_name` | `actor.application.name` |
| Application ID | `actor.app_uid` | `actor.application.uid` |
| Intune software | `package` | `product` |
| NXLog receipt time | `metadata.logged_time` | `metadata.received_time` |
| NXLog first logger | `metadata.loggers[0].logged_time` | `metadata.loggers[0].received_time` |
| Wireless SSID | `service.name` | `dst_endpoint.wifi.ssid` |
| Sysmon driver signatures | `driver.file.signature` | `driver.file.signatures` (list) |
| Sysmon module signatures | `module.file.signature` | `module.file.signatures` (list) |
| Sysmon connection initiator | `is_src_dst_assignment_known` | `initiator_id` (`1` for source) |

**Windows and Sysmon**

- Read the signer name from `unmapped.EventData.Signature`. The old `signature.certificate.issuer` field held the signer name.
- **Process access** — `unmapped.EventData.CallTrace` → `actor.process.call_stack` (list).
- **Elevation** — Use `session.is_elevated` for a logon and `process.token_elevation_type_id` for a new process.
- Under `authentication_token`, use `preauth_type_id`, `encryption_details` and `session_key_encryption_details` for Kerberos.

**Defender and ASIM**

- Use `finding_info.created_time` and `finding_info.resolved_time` for alert lifecycle timestamps. Linked findings have `finding_info.related_events[].type_id` set to `3`.
- ASIM accepts DNS transfers (`4015`) and numeric IAM actions. It uses the first entry in `users` for a single group member.
