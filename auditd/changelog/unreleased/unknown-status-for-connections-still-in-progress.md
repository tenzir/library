---
title: Unknown status for connections still in progress
type: bugfix
authors:
  - zedoraps
prs:
  - 281
created: 2026-11-29T00:30:06.334383Z
---

A `connect` system call that returns `EINPROGRESS` now has status Unknown instead of Failure. The error code stays in `status_code` and `status_detail`.
