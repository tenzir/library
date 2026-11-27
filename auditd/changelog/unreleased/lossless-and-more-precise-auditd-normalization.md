---
title: Lossless and more precise auditd normalization
type: bugfix
authors:
  - zedoraps
prs:
  - 281
created: 2026-11-27T16:42:54.579367Z
---

The `auditd` normalizer no longer drops login records or warns on repeated records, and it maps more events precisely:

- Login records no longer get lost when assembled events arrive out of time order.
- Repeated `EXECVE` records of one event no longer cause `join` warnings.
- Relative paths of `linkat`, `renameat`, and `symlinkat` resolve against the directory of the new name, and `creat` paths resolve against the working directory.
- Every system call of x86-64, i386, and AArch64 and every io_uring operation has a name.
- A credential record of another program no longer joins a login of the same session.
- Records that name neither a process nor a user no longer get an empty actor.
