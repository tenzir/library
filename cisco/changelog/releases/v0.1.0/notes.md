The Cisco package adds Identity Services Engine (ISE) syslog with OCSF 1.10 mapping, and maps Umbrella DNS to OCSF 1.10.

## 💥 Breaking changes

### One operator for Umbrella DNS to OCSF

Use `cisco::umbrella::ocsf::normalize` to normalize structured Cisco Umbrella DNS events to OCSF:

```tql
cisco::umbrella::ocsf::normalize
```

*By @mavam and @codex.*

### Unified Cisco package for Umbrella DNS

Cisco Umbrella DNS support now lives in the unified `cisco` package.

Use the new namespaced operators for file, S3, and OCSF workflows:

```tql
cisco::umbrella::dns::read
cisco::umbrella::ocsf::normalize
```

Installations that previously depended on the legacy Cisco Umbrella package must switch to the `cisco::umbrella::*` operator names.

*By @mavam and @codex in #147.*

## 🚀 Features

### Cisco ISE syslog parsing and OCSF mapping

The `cisco` package reassembles and parses Cisco Identity Services Engine (ISE) syslog and maps it to OCSF 1.10:

```tql
accept_tcp "0.0.0.0:514" {
  read_syslog accept_pri_only=true
}
cisco::ise::ocsf::normalize
```

- Segments join per ISE node and message ID within 5 seconds of the first one, configurable with `span`. Complete messages leave within about 0.1 seconds of their last segment. Incomplete ones follow as Base Events after two to three spans, or four when no more segments arrive.
- Network access, guest, MDM, and device administration logins and logins to ISE → Authentication (3002); session authorization → Authorize Session (3003).
- Commands on network devices, authorized or executed → Script Activity (1009).
- RADIUS accounting → Network Activity (4001). The counters of a stop are in `traffic`, and those of an interim update in `cumulative_traffic`.
- Configuration changes and registered devices → Entity Management (3004); passwords, guest accounts, and automatically disabled accounts → User Management (3007).
- Log deletion, processes, server reloads, and profiled endpoints → Event Log Activity (1008), Application Lifecycle (6002), Device Power State Activity (1011), and Device Inventory Info (5001).
- Alarms, diagnostics, and other messages → Base Event.

*By @zedoraps in #161.*

## 🔧 Changes

### Organization ID in Umbrella OCSF events

Umbrella OCSF events now expose the organization ID as `metadata.tenant_uid`. Numeric DNS query-type aliases are consumed once the mnemonic is represented in the normalized query.

*By @mavam in #191.*

### OCSF 1.10 mappings for Cisco Umbrella

Umbrella DNS events now use OCSF 1.10. Include both `1.9.0` and `1.10.0` in `metadata.version` when you search older and newer events together.

*By @zedoraps in #307.*

### Umbrella DNS outcomes in OCSF

Umbrella DNS events describe the whole query and response and its outcome:

- Every record is DNS Traffic (activity 6), without an opcode that the log does not state.
- `Allowed` is Allowed, and the documented `Blocked` as well as `Denied` are Denied and Blocked.
- Blocked queries are Failures; otherwise NOERROR is a Success, other response codes are Failures, and a record without a response code is Unknown.
- `severity_id` is Unknown, because the DNS log states no severity.

*By @zedoraps.*

## 🐞 Bug fixes

### Operators work with Tenzir 7 parsers

Tenzir 7 parsers keep values as strings by default and no longer accept `raw=true`. The operators drop `raw=true` and convert the values they need as types themselves.

*By @zedoraps in #288.*

### Umbrella mapping keeps text without type inference

`cisco::umbrella::dns::read` no longer infers types, and `cisco::umbrella::ocsf::map` converts times and addresses itself:

- Domains, identities, rule IDs, and organization IDs keep their text, so a query for `10.0.0.9` or `007` stays a string in `query.hostname`, and IDs keep their leading zeros.
- A structured record maps the same whether its reader inferred types or not.
- A malformed timestamp warns and keeps its text in `unmapped`.

*By @zedoraps.*
