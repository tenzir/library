The new auditd package parses Linux Audit logs, assembles the records of each audit event, combines the records of a login into one event, and maps the events to OCSF 1.10.

## 🚀 Features

### Linux Audit package

The new `auditd` package parses Linux Audit logs, assembles the records of each audit event, combines the records of a login into one event, and maps the events to OCSF:

```tql
from_file "/var/log/audit/audit.log" {
  read_lines
}
auditd::ocsf::normalize
```

- `auditd::parse` reads the native `RAW` and `ENRICHED` formats and decodes hex-encoded values, and warns about lines that are not audit records. The normalizer turns such lines into Base Events that keep their text.
- `auditd::assemble` groups the records of one system call into one event, within five seconds of its first record, whatever the time stamps of the records.
- `auditd::aggregate` combines the PAM and login records of one login into one logon, account switch, or logoff, within ten seconds.
- `auditd::ocsf::normalize` takes the sender of a line with `origin`, such as `peer.ip`, for records that do not name their host.
- `auditd::adapters::journal` and `auditd::adapters::syslog` rebuild audit records from systemd journal entries and from the Syslog messages of the audit dispatcher, and add the host to them.
- `auditd::ocsf::map` maps processes, files, network connections, logins, account changes, audit configuration, services, kernel extensions, SSH sessions, power state changes, and security module decisions. Authentication events name the program that validated the credentials, such as sshd, with its PID in `logon_process`, so that they join with the logs of that program. Events have `severity_id` 0 (Unknown), because audit records state no severity.

*By @zedoraps.*
