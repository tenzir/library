---
title: No lost OpenSSH records on quiet hosts
type: bugfix
authors:
  - zedoraps
created: 2026-12-02T10:35:18.629696Z
---

OpenSSH aggregation no longer drops a record that arrives more than 30 seconds after an earlier record of the same minute, such as a successful login after a failed password on a quiet host. A window now closes 2 minutes after its last record instead of 30 seconds, so the last events of a quiet host leave up to 2 minutes later.
