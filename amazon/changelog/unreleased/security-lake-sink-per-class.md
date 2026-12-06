---
title: Security Lake sink per class
type: bugfix
authors:
  - zedoraps
created: 2026-12-04T19:23:40.000000Z
---

`amazon::security_lake::send` works on Tenzir 7.0 again: it sends the events of each OCSF class through their own `to_amazon_security_lake` sink, because the operator takes a constant URI and role.
