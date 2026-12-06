---
title: Kunai severity and activity names
type: change
authors:
  - zedoraps
created: 2026-12-04T19:40:37.035679Z
---

The Kunai OCSF mapping now states only what Kunai reports:

- Events without a detection, and detections without a rule severity from 0 to 10, have the severity Unknown.
- Other activities of `kill`, `prctl`, `commit_creds`, and `creds_tampered` carry the event name as `activity_name`.
- The kernel symbol of a named BPF program stays in `unmapped.data.ksym`.
