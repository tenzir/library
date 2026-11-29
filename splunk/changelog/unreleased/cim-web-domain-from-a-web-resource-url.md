---
title: CIM Web domain from a web resource URL
type: bugfix
authors:
  - zedoraps
created: 2026-11-29T23:50:12.295537Z
---

OCSF Web Resources Activity events without an HTTP request, such as Sophos web control blocks, now get the CIM `url_domain` and `dest` from the host of the web resource URL instead of the whole URL.
