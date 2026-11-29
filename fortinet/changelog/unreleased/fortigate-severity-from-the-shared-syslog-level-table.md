---
title: FortiGate severity from the shared syslog level table
type: bugfix
authors:
  - zedoraps
created: 2026-11-29T21:54:39.811101Z
---

FortiGate events now take `severity_id` from the UTM severity, including `info`, or else from the log level with the shared syslog table: `emergency`, `alert`, and `critical` are Critical, `error` is Medium, `warning` is Low, and `notice`, `information`, and `debug` are Informational. An unknown UTM severity stays in `unmapped` instead of leaving `severity_id` empty, and a log without either value is Unknown.
