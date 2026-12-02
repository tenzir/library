---
title: More Suricata event types in OCSF
type: feature
authors:
  - zedoraps
created: 2026-11-26T01:49:46.288396Z
---

More Suricata EVE event types map to OCSF:

- `rdp` events become RDP Activity with the negotiation steps, cookie, client details, and failure reasons.
- `ftp_data` events and FTP data files become FTP Activity.
- `mdns` events become DNS Activity.
- `arp`, `dcerpc`, `ldap`, `pgsql`, `pop3`, `quic`, `rfb`, and `websocket` events become Network Activity. QUIC hellos add their JA3, JA3S, and JA4 fingerprints and the server name. DCE/RPC calls take their status from the response, and WebSocket frames name no initiator, since their logged addresses do not tell who sent them. PostgreSQL server errors and notices take the severity from the syslog level that PostgreSQL logs them as: `PANIC` becomes Critical, `FATAL` Medium, `ERROR` Low, and `WARNING`, `NOTICE`, `INFO`, `LOG`, and `DEBUG` Informational.
- HTTP/2 files become HTTP Activity, and HTTP/2 requests report their version.
