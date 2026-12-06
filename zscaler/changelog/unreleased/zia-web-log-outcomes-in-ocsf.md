---
title: ZIA web log outcomes in OCSF
type: change
authors:
  - zedoraps
created: 2026-12-02T11:13:29.313269Z
---

ZIA web log events carry the outcome that NSS states:

- `Allowed`, `Blocked`, `Quarantined`, and `Isolated` set `action_id` and `disposition_id`; other actions become Other with the source value.
- The threat severity sets `severity_id`; `None` states no severity and is Unknown.
- HTTP methods set `activity_id`, and response codes set the status; a blocked or quarantined request is always a Failure, and an isolated one has an Unknown status.
- `time` comes from `datetime` only; a record without a timestamp that parses has no `time` instead of the ingest time.
