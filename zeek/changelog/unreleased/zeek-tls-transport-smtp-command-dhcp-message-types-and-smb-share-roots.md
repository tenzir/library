---
title: Zeek TLS transport, SMTP client names, and DHCP message types
type: bugfix
authors:
  - zedoraps
prs:
  - 271
created: 2026-11-27T16:39:51.416277Z
---

The Zeek OCSF mappings correct a few attributes:

- Events from `ssl.log` set the transport to UDP only for a DTLS version and leave it unset otherwise, because Zeek also logs QUIC handshakes there.
- Events from `smtp.log` name the client in `src_endpoint.hostname` from the HELO/EHLO argument instead of `command`. Address literals, such as `[192.0.2.10]`, stay in `unmapped.helo`.
- DHCP Activity names other message types, such as `unknown-message-type-0`, in `activity_name`.
