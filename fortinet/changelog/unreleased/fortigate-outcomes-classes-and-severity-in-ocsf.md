---
title: FortiGate outcomes, classes, and severity in OCSF
type: bugfix
authors:
  - zedoraps
created: 2026-12-05T14:14:52Z
---

FortiGate events carry the outcome, action, and severity that the log states:

- Traffic and UTM logs set `action_id`, `disposition_id`, and the status from `action` and `utmaction`; denied sessions are Failures.
- DNS responses with an answer are NoError and Success, and non-existent domains NXDomain and Failure.
- User, certificate, configuration, and REST API logs map to Authentication, Base Event, Entity Management, and API Activity.
- `severity_id` comes from the UTM `severity` or the log `level` and is Unknown without either.
