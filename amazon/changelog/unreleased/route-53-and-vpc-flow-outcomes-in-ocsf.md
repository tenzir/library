---
title: Route 53 and VPC Flow outcomes in OCSF
type: change
authors:
  - zedoraps
created: 2026-12-02T11:28:23.420685Z
---

Route 53 Resolver and VPC Flow Log events carry the outcome the logs state:

- VPC Flow records with action `REJECT` are Failures.
- Route 53 Resolver records are DNS Traffic (activity 6), without an opcode that the log does not state, and queries that DNS Firewall blocks are Failures, also when answered with NOERROR.
- `severity_id` is Unknown, because the logs state no severity.
