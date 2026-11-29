---
title: Fitting OCSF classes for FortiGate user, certificate, configuration, and REST
  API logs
type: change
authors:
  - zedoraps
created: 2026-11-29T22:08:28.09091Z
---

More FortiGate event logs now map to the OCSF class that describes them:

- event/user logs map to Authentication only for authentication, logon, and logoff log IDs; others, such as entropy seeding, are Base Events.
- VPN certificate logs, such as `Certificate regenerated`, are Base Events with their status instead of Tunnel Activity.
- Configuration changes (log IDs 0100044546 and 0100044547) map to Entity Management, with Add, Edit, Delete, and Move as activities and the changed configuration entry as the entity.
- REST API logs map to API Activity, with the outcome from the HTTP status code.
