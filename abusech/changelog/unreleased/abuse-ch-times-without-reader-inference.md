---
title: abuse.ch times without reader inference
type: bugfix
authors:
  - zedoraps
created: 2026-12-06T10:15:38Z
---

ThreatFox indicators convert `first_seen` themselves, so OCSF `time` and `created_time` stay set when the input was read without `infer_types`. The MalwareBazaar and ThreatFox unwrap operators no longer print each row as NDJSON and parse it back.
