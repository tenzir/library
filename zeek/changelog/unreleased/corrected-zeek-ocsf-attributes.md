---
title: Corrected Zeek OCSF attributes
type: bugfix
authors:
  - zedoraps
prs:
  - 271
created: 2026-12-05T12:23:38Z
---

The Zeek OCSF mappings correct several attributes:

- Connection, DNS, and HTTP events derive their status from the connection state or response code instead of reporting Other; an unanswered TCP SYN (`S0`) is the activity Fail.
- `severity_id` comes only from a level that Zeek states, such as in `reporter.log` and `syslog.log`, and is Unknown otherwise.
- DHCP keeps several connection UIDs in `unmapped` and puts the option 15 domain on the source; HTTP declares the `host` profile only with a user.
- TLS sets UDP only for DTLS, SMTP names the client from HELO/EHLO, and Corelight's RDP `auth_success` inference stays in `unmapped`.
