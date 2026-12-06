---
title: ZIA web log outcomes in OCSF
type: change
authors:
  - zedoraps
created: 2026-12-02T11:13:29.313269Z
---

ZIA web log events carry the outcome that NSS states:

- `Allowed`, `Blocked`, `Quarantined`, and `Isolated` set `action_id` and `disposition_id`; other actions become Other with the source value.
- The threat severity sets `severity_id`, with `None` as Informational.
- HTTP methods set `activity_id`, and response codes set the status; a denied request is always a Failure.
- Records without a web log shape take `time` from `datetime` when it parses.
