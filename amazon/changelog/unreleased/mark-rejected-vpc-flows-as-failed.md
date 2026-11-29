---
title: Mark rejected VPC flows as failed
type: bugfix
authors:
  - zedoraps
created: 2026-11-29T00:46:57.528654Z
---

VPC Flow records with action `REJECT` now get OCSF `status_id` Failure.
