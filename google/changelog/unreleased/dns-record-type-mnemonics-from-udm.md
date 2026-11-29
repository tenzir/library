---
title: DNS record type mnemonics from UDM
type: bugfix
authors:
  - zedoraps
created: 2026-11-29T23:15:52.057722Z
---

UDM DNS questions give the record type as a number, which OCSF `query.type` rejected. The number now becomes its mnemonic, such as `A` for 1, or the generic form `TYPE65280` for types without one.
