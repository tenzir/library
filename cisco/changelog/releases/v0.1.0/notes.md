The Cisco package now supports syslog from Identity Services Engine (ISE) and Secure Firewall ASA. It maps both to OCSF 1.10, as well as Umbrella DNS.

## 🚀 Features

### Cisco ISE syslog parsing and OCSF mapping

The `cisco` package now reassembles and parses Cisco Identity Services Engine (ISE) syslog and maps it to OCSF 1.10:

```tql
accept_tcp "0.0.0.0:514" {
  read_syslog accept_pri_only=true
}
cisco::ise::ocsf::normalize
```

- Network access, guest, MDM, and device administration logins and logins to ISE → Authentication (3002); session authorization → Authorize Session (3003).
- Commands on network devices, authorized or executed → Script Activity (1009).
- RADIUS accounting → Network Activity (4001). The counters of a stop are in `traffic`, and those of an interim update in `cumulative_traffic`.
- Configuration changes and registered devices → Entity Management (3004); passwords, guest accounts, and automatically disabled accounts → User Management (3007).
- Log deletion, processes, server reloads, and profiled endpoints → Event Log Activity (1008), Application Lifecycle (6002), Device Power State Activity (1011), and Device Inventory Info (5001).
- Alarms, diagnostics, and other messages → Base Event.

ISE splits long messages into several syslog messages. The operator joins them by ISE node and message ID, and returns the event about 0.1 seconds after the last segment. Segments must arrive within 5 seconds of the first one, which you can change with `span`. If a segment is missing, you get a Base Event after two to three spans, or four when no more segments arrive.

*By @zedoraps in #161.*

### Cisco Secure Firewall ASA support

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

*By @zedoraps in #162.*

### One operator for Umbrella DNS to OCSF

You can now map structured Cisco Umbrella DNS events to OCSF with one operator:

```tql
cisco::umbrella::ocsf::normalize
```

*By @mavam.*

### Unified Cisco package for Umbrella DNS

Cisco Umbrella DNS support now lives in the unified `cisco` package.

Use the new namespaced operators for file, S3, and OCSF workflows:

```tql
cisco::umbrella::dns::read
cisco::umbrella::ocsf::normalize
```

The package replaces the older `cisco-umbrella` package.

*By @mavam in #147.*

## 🔧 Changes

### OCSF 1.10 mappings for Cisco Umbrella

Umbrella DNS events now use OCSF 1.10. Include both `1.9.0` and `1.10.0` in `metadata.version` when you search older and newer events together.

*By @zedoraps in #307.*

### Organization ID in Umbrella OCSF events

Umbrella OCSF events now contain the organization ID in `metadata.tenant_uid`. The number of the DNS query type no longer stays in `unmapped` when the event has its name.

*By @mavam in #191.*

### Umbrella DNS outcomes in OCSF

Umbrella DNS events now describe the query, the response, and the outcome:

- Every record is DNS Traffic (activity 6). The events have no opcode, because the log doesn't contain one.
- `Allowed` maps to Allowed. `Blocked` and `Denied` map to the action Denied and the disposition Blocked.
- A blocked query is a Failure. For other queries, NOERROR is a Success, any other response code is a Failure, and a missing one is Unknown.
- `severity_id` is Unknown, because the DNS log has no severity.

*By @zedoraps.*

## 🐞 Bug fixes

### Operators work with Tenzir 7 parsers

Tenzir 7 parsers keep values as strings by default and no longer accept `raw=true`. The operators no longer use it and convert values to other types themselves.

*By @zedoraps in #288.*

### Umbrella mapping keeps text without type inference

`cisco::umbrella::dns::read` no longer infers types, and `cisco::umbrella::ocsf::map` converts times and addresses itself:

- Domains, identities, rule IDs, and organization IDs keep their text, so a query for `10.0.0.9` or `007` stays a string in `query.hostname`, and IDs keep their leading zeros.
- A structured record maps the same whether its reader inferred types or not.
- A malformed timestamp warns and keeps its text in `unmapped`.

*By @zedoraps.*
