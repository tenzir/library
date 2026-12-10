---
title: Harmony Email labels keep their text
type: bugfix
authors:
  - zedoraps
created: 2026-12-06T16:14:38Z
---

`checkpoint::email::parse` no longer infers types in the tokens of the event description, so an email subject or a user name that looks like a date, a boolean, or an IP address, such as `2024-01-01` or `true`, stays text in OCSF instead of being dropped. The examples read without type inference.
