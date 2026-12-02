---
title: More Zeek log types in OCSF mappings
type: feature
authors:
  - zedoraps
created: 2026-11-26T01:38:19.117838Z
---

The Zeek OCSF mappings now cover many more log types instead of falling back to Base Event:

- NTP Activity for `ntp.log`, with the activity from the NTP mode.
- Authentication for `kerberos.log`, `ntlm.log`, `radius.log`, and LDAP binds in `ldap.log`. Records without a user stay Network Activity. Kerberos ticket ciphers that OCSF doesn't list, such as `RC4`, keep their name in `algorithm`.
- SMB Activity for `smb_mapping.log`, with activity Other named `Tree Connect`, and for `smb_cmd.log`, with File Open for a create that opens a file and the SMB command as activity otherwise. The share root is a folder named after the share. The status follows the severity of the NT status: Success for success codes, Unknown for warnings, such as `NO_MORE_FILES`, and for `MORE_PROCESSING_REQUIRED`, and Failure for errors, such as `ACCESS_DENIED`.
- Tunnel Activity for `tunnel.log`.
- Detection Finding for `intel.log`, `signatures.log`, and `notice_alarm.log`. An intel match in a certificate has no file evidence, and the file ID stays in `unmapped.fuid`.
- Software Inventory Info for `software.log` and Device Inventory Info for `known_hosts.log`.
- Network Activity for `snmp.log`, `sip.log`, `syslog.log`, `analyzer_debug.log`, `dpd.log`, and application protocol logs such as `mysql.log`, `postgresql.log`, `modbus.log`, `dnp3.log`, `modbus_register_change.log`, `mqtt_*.log`, `quic.log`, and `socks.log`. Events from `syslog.log` take the severity of the transported message: `EMERG`, `ALERT`, and `CRIT` become Critical, `ERR` Medium, `WARNING` Low, and `NOTICE`, `INFO`, and `DEBUG` Informational.
