---
title: Sophos severity only from named levels
type: bugfix
authors:
  - zedoraps
created: 2026-11-29T22:19:45.445294Z
---

Sophos events without a named severity now get `severity_id` 0 (Unknown) instead of 1 (Informational). Sophos XDR detections no longer copy their numeric severity score into `severity_id` and `risk_level_id`, where it produced values outside the OCSF enums; the score stays in `unmapped`.
