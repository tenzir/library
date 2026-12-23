---
title: Failed SSH negotiations and forwards
type: feature
authors:
  - zedoraps
created: 2026-12-23T16:00:00.000000Z
---

The OpenSSH normalization maps two more failures to SSH Activity:

- `Unable to negotiate with` messages keep the peer and the reason, such as `no matching host key type found`. The algorithms that the client offered are in `unmapped.offered_algorithms`.
- `connect_to` messages of failed forwards name the target in `dst_endpoint`.

Denied and failed forwards also accept a host name as target.
