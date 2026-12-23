---
title: DNS transfers and live evidence in Google UDM
type: breaking
authors:
  - zedoraps
prs:
  - 307
created: 2026-12-23T09:57:44.716949Z
---

**Update UDM class filters.** Include `4015` alongside `4003` for DNS. Keep the older query classes for results without an identifiable device.

| What to update | OCSF 1.9 | OCSF 1.10 |
|---|---|---|
| DNS transfer zone | `query.hostname` | `dns_zone` on `4015` |
| User lifecycle and permissions | `3001`, `3005` | `3007` |
| Group members | `user` | `users` (list) |
| Collection time | `metadata.logged_time` | `metadata.received_time` |
| Kernel query with a device | `5006` · `kernel` | `5040` · `query_evidence.kernel` |
| File query with a device | `5007` · `file` | `5040` · `query_evidence.file` |
| Group query with a device | `5009` · `group` | `5040` · `query_evidence.group` |

- **Live evidence** — A usable hostname, device ID, IP or MAC address qualifies a query for `5040`.
- **User Management** — Filter `activity_id` by creation (`1`), deletion (`3`), password change (`8`) or an unspecified permission change (`99`).
- **Round trips** — Preserve UDM `metadata.productEventType` and `additional` to retain transfer details. The UDM exporter uses the first group member.
