---
title: CIM status and process of failed Windows services
type: change
authors:
  - zedoraps
created: 2026-11-29T23:08:17.949683Z
---

Windows services that fail to start or stop with a failure, such as a crashed service, map to the CIM status `critical`, and a state change carries the process of the service control manager in `process_id`. Service Control Manager state reports name the service by its display name in `service_name`.
