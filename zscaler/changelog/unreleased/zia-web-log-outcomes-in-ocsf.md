---
title: ZIA web log outcomes in OCSF
type: change
authors:
  - zedoraps
created: 2026-12-02T11:13:29.313269Z
---

ZIA web log events carry the outcome that NSS states:

- `Allowed`, `Blocked`, `Quarantined`, and `Isolated` set `action_id` and `disposition_id`; blocked and quarantined requests are Failures, isolated ones Unknown, since isolation still renders the page. Other actions become Other with the source value.
- The threat severity sets `severity_id`; `None` states no severity and is Unknown.
- HTTP methods set `activity_id`, and response codes set the status; a denied request is always a Failure.
- `time` comes from `datetime` only; a record without a timestamp that parses has no `time` instead of the ingest time.
