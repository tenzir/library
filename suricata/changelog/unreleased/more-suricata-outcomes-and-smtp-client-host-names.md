---
title: More Suricata outcomes and SMTP client host names
type: change
authors:
  - zedoraps
created: 2026-11-29T00:47:37.352753Z
---

Suricata events report more outcomes and keep more source values:

- TCP flows succeed after a completed handshake and fail when the responder refuses the connection or never answers a SYN. An unanswered SYN has the activity Fail. A responder reset counts as a refusal only when Suricata saw the SYN of the originator; otherwise, such as midstream, it is a reset without an outcome. A sensor that sees only one direction reports successful connections as failed.
- DCE/RPC calls take their status from the response, and HTTP 1xx responses count as successes.
- SMB responses take their status from the severity of the NT status: warnings, such as `STATUS_NO_MORE_FILES`, are Unknown instead of Failure, and errors, such as `STATUS_ACCESS_DENIED`, stay Failure.
- The SMTP HELO/EHLO argument becomes the host name of the client instead of the `command`. Address literals such as `[192.0.2.10]` stay under `unmapped`.
- SMTP events set an Unknown status, and MQTT payloads stay under `unmapped`.
