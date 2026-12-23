---
title: Check Point mail and syslog fields in OCSF 1.10
type: breaking
authors:
  - zedoraps
prs:
  - 307
created: 2026-12-23T09:57:40.943987Z
---

**Read Reply-To addresses as a list.** The mapping wraps a reported address in a one-element list.

| What to update | OCSF 1.9 | OCSF 1.10 |
|---|---|---|
| Email evidence | `evidences[].email.reply_to` | `evidences[].email.reply_to_list` |
| Syslog facility | `unmapped.syslog.facility` | `metadata.log_facility_id` |
