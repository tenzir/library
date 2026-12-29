---
title: Okta activities, outcomes, and severity in OCSF
type: change
authors:
  - zedoraps
created: 2026-12-02T11:28:21.373941Z
---

Okta OCSF events carry the activity, outcome, and severity that the event states:

- Event types map to fitting activities, such as Group Management Create or Assign Privileges; event types without one, such as `application.user_membership.restore`, are Other with the event type as `activity_name`.
- An `ALLOW` outcome sets the Allowed action and leaves the status Unknown, `DENY` sets the Denied action and the status Failure, and `CHALLENGE` sets the Challenge disposition. Outcomes without an OCSF status, such as `SKIPPED`, are the status Other, and Detection Findings keep the outcome in `unmapped`.
- `severity_id` comes from the risk level, then from the Okta `severity`, and is Unknown otherwise.
- API Activity events carry the event type as `api.operation`.
- The event `uuid` is `metadata.original_event_uid`, and the organization of the autonomous system is `src_endpoint.autonomous_system.name`.
- Fields without an OCSF attribute stay in `unmapped`, such as `transaction`, `request`, `legacyEventType`, and the `origin` and `authnRequestId` of the debug data.
