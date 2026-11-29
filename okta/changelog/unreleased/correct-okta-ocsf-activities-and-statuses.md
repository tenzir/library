---
title: Correct Okta OCSF activities and statuses
type: bugfix
authors:
  - zedoraps
created: 2026-11-29T00:36:00.31529Z
---

Okta OCSF events now get the activity and status that the event type and outcome state:

- `group.lifecycle.create` maps to Group Management Create, and `group.privilege.grant` and `group.privilege.revoke` map to Assign and Revoke Privileges.
- `user.mfa.factor.activate` maps to MFA Factor Enable, and `user.mfa.factor.deactivate` and `user.mfa.factor.reset_all` map to MFA Factor Disable.
- `policy.rule.deactivate` maps to Entity Management Deactivate.
- Authentication events of type `user.authentication.auth_via_*` map to Logon, and other unknown types to Other.
- Events with activity Other carry the Okta event type as `activity_name`, and a `CHALLENGE` outcome sets `status`, `action`, and the Challenge disposition.
- Detection Findings no longer derive the finding status from the outcome; the outcome stays in `unmapped`.
- API Activity no longer sets an `api.operation` that the event does not contain.
- The Okta `severity` field stays in `unmapped`.
