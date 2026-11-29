---
title: NoError and Success for FortiGate DNS responses with an answer
type: change
authors:
  - zedoraps
created: 2026-11-29T22:08:17.856711Z
---

FortiGate DNS responses that carry an answer address now get `rcode_id` 0 (NoError) and `status_id` 1 (Success), because the name resolved. Blocked responses stay Failure.
