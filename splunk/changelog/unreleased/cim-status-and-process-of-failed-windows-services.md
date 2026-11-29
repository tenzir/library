---
title: CIM status and process of failed Windows services
type: change
authors:
  - zedoraps
created: 2026-11-29T23:08:17.949683Z
---

Windows Service Activity events with a failed status, such as a crashed service, map to the CIM status `critical`, and carry the reporting process in `process_id`. Service Control Manager state reports name the service by its display name in `service_name`.
