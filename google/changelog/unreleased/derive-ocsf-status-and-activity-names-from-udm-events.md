---
title: Derive OCSF status and activity names from UDM events
type: bugfix
authors:
  - zedoraps
created: 2026-11-29T00:45:38.191425Z
---

UDM events mapped to OCSF now carry the status and activity that the UDM record states:

- `NETWORK_HTTP`, `NETWORK_DHCP`, and `NETWORK_FTP` events stay in their class when the method, message type, or command has no OCSF activity, with activity Other and the source value as `activity_name`, instead of becoming Network Activity.
- Events with activity Other carry the UDM event type as `activity_name`.
- HTTP status is Success for response codes 100–399 and Failure for 400–599.
- DNS status is Success for `NOERROR` and Failure for other response codes; codes outside the OCSF enum map to `rcode_id` Other with the code in `rcode`.
- `USER_LOGIN` and `USER_LOGOUT` status comes from the first security result action: `ALLOW` is Success, `BLOCK` and `FAIL` are Failure.
