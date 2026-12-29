---
title: Umbrella DNS outcomes in OCSF
type: change
authors:
  - zedoraps
created: 2026-12-02T11:16:45.547149Z
---

Umbrella DNS events now describe the query, the response, and the outcome:

- Every record is DNS Traffic (activity 6). The events have no opcode, because the log doesn't contain one.
- `Allowed` maps to Allowed. `Blocked` and `Denied` map to the action Denied and the disposition Blocked.
- A blocked query is a Failure. For other queries, NOERROR is a Success, any other response code is a Failure, and a missing one is Unknown.
- `severity_id` is Unknown, because the DNS log has no severity.
