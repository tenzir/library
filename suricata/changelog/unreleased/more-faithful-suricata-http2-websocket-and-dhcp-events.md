---
title: More faithful Suricata HTTP/2 and DHCP events
type: bugfix
authors:
  - zedoraps
created: 2026-11-27T16:53:06.430449Z
---

Suricata HTTP/2 and DHCP events map more faithfully to OCSF:

- HTTP/2 URLs take the port from the `:authority` header instead of keeping it in the host name, and the port identifies the server that sent a file.
- DHCP events keep a packet address that the assigned address replaces, such as `255.255.255.255`, under `unmapped`.
