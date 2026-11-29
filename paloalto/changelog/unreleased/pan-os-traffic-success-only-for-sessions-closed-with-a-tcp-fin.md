---
title: PAN-OS Traffic success only for sessions closed with a TCP FIN
type: change
authors:
  - zedoraps
created: 2026-11-29T23:10:16.052709Z
---

Allowed PAN-OS Traffic end records are now a Success only when the session ended with `tcp-fin`. A reset, a timeout such as `aged-out`, or another end reason leaves `status_id` 0 (Unknown); denied sessions stay Failure.
