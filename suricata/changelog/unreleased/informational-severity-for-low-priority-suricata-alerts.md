---
title: Informational severity for low-priority Suricata alerts
type: bugfix
authors:
  - zedoraps
prs:
  - 272
created: 2026-11-29T21:59:20.288035Z
---

Alerts with a priority above 4, such as `severity: 5` or `severity: 255`, have the severity Informational instead of Unknown, like priority 4.
