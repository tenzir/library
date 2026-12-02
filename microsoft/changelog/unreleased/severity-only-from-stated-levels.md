---
title: Severity only from stated levels
type: change
authors:
  - zedoraps
created: 2026-12-02T09:00:00.000000Z
---

`severity_id` comes only from a severity or level that the source states, instead of fixed values:

- Windows events take it from their level: Critical is Critical, Error is Medium, Warning is Low, and Information and Verbose are Informational. Log Always, the level of most Security events, is Unknown.
- Winlogbeat without the event XML renders Log Always as `information`, so such events are Informational.
- Defender threats without a threat severity take the Windows level.
- Entra ID and Intune events without a severity or risk level are Unknown.
