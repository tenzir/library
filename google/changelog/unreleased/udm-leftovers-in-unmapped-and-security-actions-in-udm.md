---
title: UDM leftovers in unmapped and security actions in UDM
type: change
authors:
  - zedoraps
created: 2026-11-29T23:00:41.623157Z
---

The UDM mappings now lose less in both directions:

- UDM events of every OCSF class keep the UDM fields without an OCSF attribute in `unmapped`, not only Base Events.
- OCSF events mapped to UDM write `securityResult.action` from `action_id` and `disposition_id`, such as `BLOCK` for Denied or `QUARANTINE` for Quarantined, and authentications without an action write it from `status_id`.
