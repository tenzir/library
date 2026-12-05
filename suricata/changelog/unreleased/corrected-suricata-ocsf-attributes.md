---
title: Corrected Suricata OCSF attributes
type: bugfix
authors:
  - zedoraps
prs:
  - 272
created: 2026-12-05T12:24:19Z
---

The Suricata OCSF mappings correct several attributes:

- TCP flows report Open, Close, Reset, Refuse, or Fail and a status from their TCP state; an unanswered SYN is the activity Fail.
- `severity_id` comes only from a severity that Suricata states, such as the rule's signature severity or the alert priority, and is Unknown otherwise.
- SMB, HTTP, SMTP, DCE/RPC, and MQTT events take their status from the protocol's own result.
- SNMP and SIP messages are traffic with their initiator, and FTP and SMB commands without an OCSF activity use Other with the command as name.
- HTTP/2 URLs take the port from `:authority`, control frames become Network Activity, and SMTP names the client from HELO/EHLO.
- Values the mapping doesn't use, such as additional DNS questions and unused fallback fields, stay in `unmapped`.
