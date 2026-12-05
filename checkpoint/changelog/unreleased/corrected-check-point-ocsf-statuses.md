---
title: Corrected Check Point OCSF statuses
type: bugfix
authors:
  - zedoraps
created: 2026-12-05T14:14:52Z
---

Check Point events report only the outcome that the log states:

- Allowed or modified activities, such as `Accept`, have the status Unknown instead of Success; denied activities stay Failure.
- Successful Harmony Endpoint updates have the status Success.
- Unused Harmony Email fallback fields, such as `sender` next to `sender_address`, stay in `unmapped`.
