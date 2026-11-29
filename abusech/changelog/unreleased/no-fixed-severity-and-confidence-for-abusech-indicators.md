---
title: No fixed severity and confidence for abuse.ch indicators
type: change
authors:
  - zedoraps
created: 2026-11-29T22:52:36.758599Z
---

URLhaus, Feodo Tracker, SSLBL, and MalwareBazaar indicators no longer get a fixed `osint.severity_id` 4 and `confidence_id` 3, which the feeds do not state, and every abuse.ch OSINT Inventory Info event has `severity_id` 0 (Unknown) instead of 1. ThreatFox keeps its confidence from the feed.
