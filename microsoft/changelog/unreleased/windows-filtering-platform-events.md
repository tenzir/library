---
title: Windows Filtering Platform events
type: change
authors:
  - zedoraps
created: 2026-12-02T09:00:00.000000Z
---

Windows Filtering Platform events keep the source and destination that Windows names, so the remote peer of an inbound connection is the source, and map more events:

- Dropped packets 5152 map to Network Activity Traffic, listens 5154 to Listen, and binds 5158 to Other named by their layer.
- Permitted events have status Unknown, since the permission says nothing about the outcome of the connection. Blocked and dropped events stay Failure.
- A filter ID of 0 names no firewall rule.
