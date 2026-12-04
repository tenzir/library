---
title: Unused PAN-OS values stay in unmapped
type: change
authors:
  - zedoraps
created: 2026-12-04T18:58:15.000000Z
---

GlobalProtect records with both a reason and an error, and records with both a protocol and an IP protocol, keep the value that the mapping does not use in `unmapped` instead of dropping it. The same holds for a WildFire sender or recipient that is no email address.
