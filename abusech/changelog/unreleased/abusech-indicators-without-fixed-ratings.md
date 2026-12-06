---
title: abuse.ch indicators without fixed ratings
type: change
authors:
  - zedoraps
created: 2026-12-02T11:28:25.842353Z
---

abuse.ch indicators carry only the ratings that the feeds state:

- URLhaus, Feodo Tracker, SSLBL, and MalwareBazaar set no `osint.severity_id` or `confidence_id`; ThreatFox keeps its confidence from the feed.
- OSINT Inventory Info events have the severity Unknown.
- The ThreatFox Malpedia name `malware` stays in `unmapped` next to a printable malware name.
