---
title: FortiGate outcomes and actions in OCSF
type: bugfix
authors:
  - zedoraps
created: 2026-11-29T00:49:27.800895Z
---

FortiGate events now carry the outcome and action that the log states:

- Traffic logs set `action_id` and `disposition_id` from `action` and `utmaction`, `status_id` Failure for denied sessions and Success for sessions closed with a FIN, and activity Open for `action="start"`.
- UTM logs set `action_id` with `disposition_id`, and map `passthrough`, `detected`, and `log-only`; denied activity sets `status_id` Failure.
- Web filter logs take the activity and `http_request.http_method` from `httpmethod`.
- DNS responses for a non-existent domain set `rcode_id` NXDomain and `status_id` Failure.
- Actions and event types outside the known vocabulary become activity or disposition Other with the source value as the name instead of being dropped.
