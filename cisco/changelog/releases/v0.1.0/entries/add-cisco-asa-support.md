---
title: Cisco Secure Firewall ASA support
type: feature
authors:
  - zedoraps
prs:
  - 162
created: 2026-06-18T00:00:00Z
---

The `cisco` package now parses Cisco Secure Firewall ASA syslog and maps it to OCSF 1.10:

```tql
accept_tcp "0.0.0.0:1470" {
  read_syslog accept_pri_only=true, raw_message=raw
}
cisco::asa::ocsf::normalize
```

- Connections, address translations, denied and dropped packets, and Botnet Traffic Filter hits → Network Activity (4001).
- Logins and logouts on the device and through AAA, the cut-through proxy, or WebVPN → Authentication (3002).
- AnyConnect, IKEv2, and other VPN sessions → Tunnel Activity (4014).
- Executed commands → Script Activity (1009).
- Changes to local users → User Management (3007).
- Intrusion signatures and threat detection → Detection Finding (2004).
- Other ASA messages → Base Event, with the message ID in `metadata.event_code`. Firepower messages (`%FTD-`) and other input also become Base Events, but we don't parse them.

You can pass raw lines, the output of `read_syslog`, or events from a log shipper. The header can use the EMBLEM or RFC 5424 format, come from a relay, or lack the priority, timestamp, or device ID. If your firewall logs local times without a time zone, set `timezone`. If you replay old logs without a year, set `reference`.

To inspect or route the parsed events before mapping them, call `cisco::asa::parse` and `cisco::asa::ocsf::map` yourself.
