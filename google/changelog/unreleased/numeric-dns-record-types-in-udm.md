---
title: Numeric DNS record types in UDM
type: bugfix
authors:
  - zedoraps
created: 2026-11-29T23:32:20.001804Z
---

OCSF DNS events mapped to UDM now write `network.dns.questions.type` as the record type number, such as 1 for `A` or 65280 for `TYPE65280`, instead of the mnemonic string.
