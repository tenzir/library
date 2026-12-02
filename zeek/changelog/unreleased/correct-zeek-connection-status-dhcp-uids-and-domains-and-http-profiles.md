---
title: Correct Zeek connection, DNS, and HTTP statuses, DHCP UIDs and domains, and HTTP profiles
type: change
authors:
  - zedoraps
created: 2026-11-26T01:38:20.321286Z
---

The Zeek OCSF mappings correct a few attributes:

- Network Activity from `conn.log` derives the status from the connection state instead of reporting Other: Success for TCP connections that ended normally or are still open (`SF`, `S1`) and for UDP flows that Zeek saw in both directions (`SF`), Failure for TCP `S0` and `REJ`, and Unknown otherwise, including resets and half-closed connections after the handshake (`RSTO`, `RSTR`, `S2`, `S3`), one-way UDP flows, and ICMP. TCP `S0`, an unanswered SYN, has the activity Fail instead of Open. `status_code` keeps the state.
- DHCP Activity sets `metadata.correlation_uid` only for a single connection and keeps several UIDs in `unmapped.uids`. The domain of option 15 moves from `dst_endpoint` to `src_endpoint`.
- HTTP Activity declares the `host` profile only for requests with a user name, and responses with a `1xx` status, such as `101`, have the status Success.
- DNS Activity has the status Success for the response code `NOERROR` and Failure for any other response code.
