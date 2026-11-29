---
title: Unknown status for Sophos SIEM detections
type: bugfix
authors:
  - zedoraps
created: 2026-11-29T22:19:44.424867Z
---

Detection Findings from Sophos SIEM events now get `status_id` 0 (Unknown) instead of a fixed 1 (New), because the events state no finding status.
