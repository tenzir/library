---
title: Umbrella DNS outcomes in OCSF
type: change
authors:
  - zedoraps
created: 2026-12-02T11:16:45.547149Z
---

Umbrella DNS events describe the whole query and response and its outcome:

- Every record is DNS Traffic (activity 6), without an opcode that the log does not state.
- `Allowed` is Allowed, and the documented `Blocked` as well as `Denied` are Denied and Blocked.
- Blocked queries are Failures; otherwise NOERROR is a Success, other response codes are Failures, and a record without a response code is Unknown.
- `severity_id` is Unknown, because the DNS log states no severity.
