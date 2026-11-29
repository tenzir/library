---
title: Umbrella DNS status from the response code
type: bugfix
authors:
  - zedoraps
created: 2026-11-29T01:01:28.025038Z
---

Cisco Umbrella DNS events now set `status_id` from the response: Success for NOERROR, Failure for other response codes and denied queries, and Unknown without a response code.
