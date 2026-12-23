---
title: Splunk CIM conversions for OCSF 1.10
type: change
authors:
  - zedoraps
prs:
  - 307
created: 2026-12-23T09:57:51.201398Z
---

**Update CIM account and DNS filters.** The exporter still accepts account events from classes `3001` and `3005`.

| What to update | OCSF 1.9 | OCSF 1.10 |
|---|---|---|
| Account changes | `3001` | `3007` |
| User privilege grants and revocations | `3005` · activities `1`, `2` | `3007` · activities `14`, `15` |
| Account identity on import | `user_result` | `user` |
| Group members | `user` | `users` (list) |
| Privilege and vulnerability targets | `resource` | `resources` (list) |
| Application on file hosting and web resource events | `actor.app_name` | `actor.application.name` |
| DNS transaction ID | `query.packet_uid` | `transaction_id` |
| DNS transfers | `4003` · `query.hostname` | `4015` · `dns_zone` |
| Transfer answers | `answers` | `records` |
| Transfer timestamps | `query_time`, `response_time` | `start_time`, `end_time` |

- **Account actions** — On `3007`, use `activity_id` values `3` for deletion, `8` for password changes and `9` for resets.
- **Account export** — Supply the changed account in `updated_user`. The exporter also accepts `user_result`.
- **Applications** — The exporter reads `actor.application.name` and falls back to `actor.app_name`.
- **DNS** — Keep `4003` for ordinary DNS. Include `4015` for zone transfers.
