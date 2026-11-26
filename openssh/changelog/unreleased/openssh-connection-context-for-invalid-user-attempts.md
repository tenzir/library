---
title: OpenSSH connection context for invalid-user attempts
type: bugfix
authors:
  - zedoraps
created: 2026-11-26T23:32:57.654337Z
---

At the `VERBOSE` log level, the `Connection from` record of an attempt with an invalid user now joins the failed Authentication event and sets its `dst_endpoint`, instead of becoming a separate Base Event.
