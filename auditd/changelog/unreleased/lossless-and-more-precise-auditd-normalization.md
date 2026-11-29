---
title: Lossless and more precise auditd normalization
type: bugfix
authors:
  - zedoraps
prs:
  - 281
created: 2026-11-27T16:42:54.579367Z
---

The `auditd` normalizer no longer drops records, completes events within seconds, and maps more events precisely:

- The kernel records that auditd writes after its start record, stamped up to minutes earlier, are no longer dropped as late.
- Events complete within five seconds of their first record, and hosts whose clocks run behind no longer lose records. A burst of records, such as a small file, always assembles the same way.
- `auditd::parse` warns on lines that are not Linux Audit records, and accepts leading whitespace. Such lines, for example status messages of a forwarder, become Base Events that keep their text in `message` and `raw_data`. `auditd::ocsf::normalize` takes their time from the new `time` argument, such as the Syslog timestamp after `auditd::adapters::syslog`.
- Login records no longer get lost when assembled events arrive out of time order, and logins complete within ten seconds.
- Repeated `EXECVE` records of one event no longer cause `join` warnings.
- Relative paths of `linkat`, `renameat`, and `symlinkat` resolve against the directory of the new name, and `creat` paths resolve against the working directory.
- Every system call of x86-64, i386, and AArch64 and every io_uring operation has a name.
- A credential record of another program no longer joins a login of the same session.
- Records that name neither a process nor a user no longer get an empty actor.
- Parsing and assembly take about half the CPU time.
