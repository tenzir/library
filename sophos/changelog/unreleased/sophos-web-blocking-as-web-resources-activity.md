---
title: Sophos web blocking as Web Resources Activity
type: change
authors:
  - zedoraps
created: 2026-11-29T23:06:49.388174Z
---

Sophos web control blocks now map to Web Resources Activity (6001) with activity Read, `action_id` 2 (Denied), and `disposition_id` 2 (Blocked) instead of HTTP Activity without an activity. A URL in the event description becomes the web resource.
