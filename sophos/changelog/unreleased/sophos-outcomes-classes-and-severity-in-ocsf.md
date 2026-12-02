---
title: Sophos outcomes, classes, and severity in OCSF
type: change
authors:
  - zedoraps
created: 2026-12-02T11:16:46.954827Z
---

Sophos events carry only the outcome and severity that the source states:

- Web control blocks map to Web Resources Activity (6001) with activity Read, Denied and Blocked, and Failure; a URL in the event description becomes the web resource.
- Detection Findings from SIEM events have an Unknown status, because the events state none.
- `severity_id` comes from the named severity levels and is Unknown without one. The numeric severity score of XDR detections, which Sophos does not map to named levels, stays in `unmapped`.
