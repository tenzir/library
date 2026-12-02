---
title: FortiGate outcomes, classes, and severity in OCSF
type: change
authors:
  - zedoraps
created: 2026-12-02T11:16:43.944857Z
---

FortiGate events carry the outcome, action, and severity that the log states:

- Traffic logs set `action_id` and `disposition_id` from `action` and `utmaction`; denied sessions are Failures, sessions closed with a FIN are Successes, other session ends are Unknown, and `action="start"` is the activity Open.
- UTM logs set `action_id` with `disposition_id`, including `passthrough`, `detected`, and `log-only`, and denied activities are Failures.
- Web filter logs take the activity and `http_request.http_method` from `httpmethod`.
- DNS responses with an answer address are NoError and Success, and those for a non-existent domain NXDomain and Failure.
- Actions and event types outside the known vocabulary become Other with the source value as the name.
- event/user logs map to Authentication only for authentication, lockout, logon, and logoff log IDs; VPN certificate logs are Base Events with their status; configuration changes map to Entity Management; REST API logs map to API Activity.
- `severity_id` comes from the UTM `severity`, or else from `level` with the shared syslog table, and is Unknown without either.
