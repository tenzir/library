---
title: Zeek TLS transport, SMTP command, DHCP message types, Kerberos ciphers, and SMB share roots
type: bugfix
authors:
  - zedoraps
prs:
  - 271
created: 2026-11-27T16:39:51.416277Z
---

The Zeek OCSF mappings correct a few attributes:

- Events from `ssl.log` leave the transport protocol unset, because Zeek also logs DTLS and QUIC handshakes over UDP.
- Email Activity keeps the HELO/EHLO host name in `unmapped.helo` instead of `command`.
- DHCP Activity names other message types, such as `unknown-message-type-0`, in `activity_name`.
- Authentication from `kerberos.log` names ticket ciphers that OCSF doesn't list, such as `RC4`, in `algorithm`.
- SMB Activity from `smb_cmd.log` reports the share root as a folder named after the share instead of a file named `<share_root>`.
