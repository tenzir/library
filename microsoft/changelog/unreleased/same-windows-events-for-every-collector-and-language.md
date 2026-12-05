---
title: Same Windows events for every collector and language
type: feature
authors:
  - zedoraps
prs:
  - 273
created: 2026-12-05T12:24:57Z
---

Windows events map the same whether they come as Windows Event XML or through Winlogbeat, NXLog, or Fluent Bit, and on German Windows:

- Winlogbeat events with `include_xml: true` map from their event XML; without it, they keep their time, process IDs, and event data.
- Service Control Manager events read language-independent codes, such as the binary service state of 7036.
- Event XML keeps line breaks and binary data, GUIDs are lower case for every collector, and PowerShell 7 events map like Windows PowerShell.
