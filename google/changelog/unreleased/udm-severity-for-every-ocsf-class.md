---
title: UDM severity for every OCSF class
type: bugfix
authors:
  - zedoraps
created: 2026-11-29T22:41:55.994405Z
---

Every OCSF class now takes `severity_id` from `securityResult.severity`, and events without one get 0 (Unknown) instead of 1 (Informational).
