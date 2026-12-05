---
title: Corrected Windows OCSF attributes
type: bugfix
authors:
  - zedoraps
prs:
  - 273
created: 2026-12-05T12:24:57Z
---

The Windows and Microsoft OCSF mappings correct several attributes:

- `severity_id` comes only from a stated level or severity and is Unknown otherwise, such as for Log Always.
- Statuses follow what the source states: DNS response codes, Kerberos and NTLM error reasons, Entra ID interrupts and audit results, and permitted Filtering Platform connections, which are Unknown.
- Scheduled tasks get the decimal `ClientProcessId`, 4662 with only read rights is Read, 4771 is Preauth, and 4663 takes its activity from a single access right.
- Microsoft Graph IP addresses are converted to `ip`, and client addresses that aren't IP addresses, such as host names, stay in `unmapped`.
- Unused fallback fields stay in `unmapped`, and BITS URLs mask a password as `****`.
