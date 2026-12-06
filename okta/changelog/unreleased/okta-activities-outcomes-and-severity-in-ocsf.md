---
title: Okta activities, outcomes, and severity in OCSF
type: change
authors:
  - zedoraps
created: 2026-12-02T11:28:21.373941Z
---

Okta OCSF events carry the activity, outcome, and severity that the event states:

- Event types map to fitting activities, such as Group Management Create or Assign Privileges; event types without one are Other with the event type as `activity_name`.
- A `CHALLENGE` outcome sets the Challenge disposition, a `SKIPPED` outcome is the status Other, and Detection Findings keep the outcome in `unmapped`.
- `severity_id` comes from the risk level, then from the Okta `severity`, and is Unknown otherwise.
- `debugContext.debugData.origin` stays in `unmapped`.
