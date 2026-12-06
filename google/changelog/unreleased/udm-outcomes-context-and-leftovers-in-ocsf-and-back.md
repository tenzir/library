---
title: UDM outcomes, context, and leftovers in OCSF and back
type: change
authors:
  - zedoraps
created: 2026-12-02T11:28:22.240838Z
---

The UDM mappings carry more of the record in both directions:

- Events keep their class when the UDM value has no OCSF activity, with activity Other and the source value as `activity_name`.
- HTTP and DNS status come from the response code, and `securityResult.action` and `securityResult.severity` set the action, disposition, and severity; entities have the severity Unknown.
- `network.direction`, the logon type, and DNS record types map to their OCSF attributes.
- UDM fields without an OCSF attribute stay in `unmapped`.
- Events have a `src_endpoint` or `dst_endpoint` only when UDM describes the principal or the target.
- OCSF events mapped to UDM write `securityResult.action` and numeric DNS record types.
