---
title: Same Windows events for every collector and language
type: bugfix
authors:
  - zedoraps
created: 2026-11-26T02:48:29.950263Z
---

Windows events map the same for every collector and language:

- Windows Event XML keeps the line breaks of values, such as PowerShell script blocks, and the binary data, such as the service state of Service Control Manager events.
- Winlogbeat records parsed with `parse_json(raw=true)` keep their time, and German audit keywords keep the outcome.
- Service Control Manager events of German Windows map their states and start and service types, and 7036 reads the state from its language-independent binary data.
- Client addresses that are not IP addresses, such as host names, stay in `unmapped`.
- Directory access rights `Delete Child`, `Write Self`, and `List Object` of 4662 render by name.
- BITS transfer job parameters 16403 without a process path no longer get a process file without a name.
- BITS URLs map their port, query string, and IPv6 host, and no longer get a path they do not have.
- Fluent Bit events write their GUIDs, such as logon, process, and provider GUIDs, in lower case, like Windows Event XML and Winlogbeat.
- Winlogbeat events without event XML get numeric process and thread IDs also when a JSON reader keeps them strings.
- The Remote Desktop settings `RestrictedAdminMode` and `RemoteCredentialGuard` of 4624 and the failure reason `Account currently disabled.` of 4625 render as text.
