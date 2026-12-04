---
title: Unused Zeek RDP authentication inference stays in unmapped
type: change
authors:
  - zedoraps
created: 2026-12-04T23:00:00.000000Z
---

Zeek RDP events keep Corelight's `auth_success` inference in `unmapped` when Zeek's own `result` sets the status, instead of dropping it.
