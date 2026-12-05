---
title: More Zeek logs in OCSF mappings
type: feature
authors:
  - zedoraps
prs:
  - 271
created: 2026-12-05T12:23:38Z
---

The Zeek OCSF mappings cover many more log types instead of falling back to Base Event:

- NTP Activity for `ntp.log`.
- Authentication for `kerberos.log`, `ntlm.log`, `radius.log`, and LDAP binds.
- SMB Activity for `smb_mapping.log` and `smb_cmd.log`.
- Tunnel Activity for `tunnel.log`.
- Detection Finding for `intel.log`, `signatures.log`, and `notice_alarm.log`.
- Software and Device Inventory Info for `software.log` and `known_hosts.log`.
- Network Activity for `snmp.log`, `sip.log`, `syslog.log`, and application protocols such as MySQL, PostgreSQL, Modbus, DNP3, MQTT, QUIC, and SOCKS.
- Base Event with a descriptive `message` for `files.log` and `x509.log`.
