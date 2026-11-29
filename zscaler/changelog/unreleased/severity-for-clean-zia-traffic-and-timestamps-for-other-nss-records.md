---
title: Severity for clean ZIA traffic and timestamps for other NSS records
type: change
authors:
  - zedoraps
created: 2026-11-29T21:23:09.95343Z
---

ZIA web log records with the threat severity `None` now get `severity_id` 1 (Informational), and records without a web log shape take `time` from their `datetime` field when it is present.
