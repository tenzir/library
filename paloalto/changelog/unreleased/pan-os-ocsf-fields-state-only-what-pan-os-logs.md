---
title: PAN-OS OCSF fields state only what PAN-OS logs
type: change
authors:
  - zedoraps
created: 2026-11-29T01:01:29.355809Z
---

`paloalto::ocsf::normalize` now derives status and severity only from what a record states, and keeps unused values in `unmapped`:

- Records without a severity column have `severity_id` 0 (Unknown).
- Allowed Traffic end records are a Success only when the session ended with `tcp-fin`.
- URL Filtering events that the firewall didn't block take the status from the HTTP response code, and GlobalProtect Base Events from their `status` column.
- GlobalProtect events take `status_detail` only from the `error` column; the quarantine `reason` stays in `unmapped`, and the message is no longer copied.
- Placeholders such as the application `incomplete` or the end reason `n/a` stay out of OCSF fields.
- A user column `x-fwd-for: <address>` becomes an intermediate address instead of a user.
- Application characteristics become a list, and alternative values that the mapping doesn't use stay in `unmapped`.
