---
title: ZIA web log outcomes in OCSF
type: change
authors:
  - zedoraps
created: 2026-12-02T11:13:29.313269Z
---

ZIA web log events carry the outcome that NSS states:

- `Allowed`, `Blocked`, `Quarantined`, and `Isolated` set `action_id` and `disposition_id`; `Quarantined` and `Isolated` are Denied with the dispositions Quarantined and Isolated, and other actions become Other with the source value.
- The threat severity sets `severity_id`, with `None` as Informational.
- Every OCSF HTTP method sets `activity_id`; other methods become Other with the method as `activity_name`.
- Response codes 100–399 are Success and 400–599 Failure, a denied request is always Failure, and anything else is Unknown.
- Records without a web log shape take `time` from `datetime` when it parses and fall back to the ingest time otherwise.
