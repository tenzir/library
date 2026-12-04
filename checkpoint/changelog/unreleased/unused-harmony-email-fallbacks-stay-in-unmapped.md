---
title: Unused Harmony Email fallback fields stay in unmapped
type: change
authors:
  - zedoraps
created: 2026-12-04T23:00:00.000000Z
---

Harmony Email & Collaboration events keep `scan_engine`, `subject`, `sender_address`, and `sender` in `unmapped` when the OCSF mapping took another field for the analytic or the email evidence and the value differs, instead of dropping them.
