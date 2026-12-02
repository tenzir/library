---
title: Entra ID sign-in interrupts and audit results
type: change
authors:
  - zedoraps
created: 2026-12-02T09:00:00.000000Z
---

Entra ID sign-ins with an error code that Microsoft names an interrupt, such as 50074, have status Other with `status` `Interrupted` instead of Failure. Directory audits keep their `result` in `unmapped.result`.
