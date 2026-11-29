---
title: Unknown severity for Cloudflare events
type: bugfix
authors:
  - zedoraps
created: 2026-11-29T21:41:26.814154Z
---

Cloudflare events now get `severity_id` 0 (Unknown) instead of a fixed 1 (Informational), because Logpush records state no severity.
