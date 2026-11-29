---
title: Zeek TLS transport, SMTP client names, certificate matches, DHCP message types, Kerberos ciphers, and SMB share roots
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
- Detection Finding for an intel match in a certificate has no file evidence, and the file ID stays in `unmapped.fuid`.
- DHCP Activity names other message types, such as `unknown-message-type-0`, in `activity_name`.
- Authentication from `kerberos.log` names ticket ciphers that OCSF doesn't list, such as `RC4`, in `algorithm`.
- SMB Activity from `smb_cmd.log` reports the share root as a folder named after the share instead of a file named `<share_root>`.
