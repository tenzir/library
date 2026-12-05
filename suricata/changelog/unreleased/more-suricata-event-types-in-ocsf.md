---
title: More Suricata event types in OCSF
type: feature
authors:
  - zedoraps
prs:
  - 272
created: 2026-12-05T12:24:19Z
---

More Suricata EVE event types map to OCSF:

- `rdp` becomes RDP Activity.
- `ftp_data` and FTP data files become FTP Activity.
- `mdns` becomes DNS Activity.
- `arp`, `dcerpc`, `ldap`, `pgsql`, `pop3`, `quic`, `rfb`, and `websocket` become Network Activity; QUIC adds its JA3, JA3S, and JA4 fingerprints.
- HTTP/2 files become HTTP Activity.
