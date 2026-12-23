---
title: Kunai process signals in OCSF 1.10
type: breaking
authors:
  - zedoraps
prs:
  - 307
created: 2026-12-23T09:57:45.837683Z
---

- **Termination requests** — `unmapped.data.signal` → `terminating_signal_id` for `SIGINT` (`2`), `SIGQUIT` (`3`), `SIGABRT` (`6`), `SIGKILL` (`9`) and `SIGTERM` (`15`).
- **Other signals** — `SIGHUP` moves from Terminate (`2`) to Send Signal (`99`). Read the original name from `unmapped.data.signal`, as for `SIGUSR1`.
