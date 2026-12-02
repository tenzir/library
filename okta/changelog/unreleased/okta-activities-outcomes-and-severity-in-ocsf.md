---
title: Okta activities, outcomes, and severity in OCSF
type: change
authors:
  - zedoraps
created: 2026-12-02T11:28:21.373941Z
---

Okta OCSF events carry the activity, outcome, and severity that the event states:

- Event types map to the fitting activities, such as Group Management Create for `group.lifecycle.create`, Assign and Revoke Privileges, MFA Factor Enable and Disable, Entity Management Deactivate and Resume, and Logon for `user.authentication.auth_via_*`. Event types without a fitting activity, such as `policy.rule.action.execute` and `user.lifecycle.password_mass_expiry`, are Other with the event type as `activity_name`.
- A `CHALLENGE` outcome sets `status`, `action`, and the Challenge disposition. Detection Findings keep the outcome in `unmapped` instead of deriving a finding status, and API Activity sets no `api.operation` that the event lacks.
- `severity_id` comes from the risk level in `debugData.risk` or in the JSON of `debugData.logOnlySecurityData`, then from the Okta `severity` with the shared syslog table (`DEBUG` and `INFO` Informational, `WARN` Low, `ERROR` Medium), and is Unknown otherwise. The risk text stays in `unmapped`, and so does the Okta `severity` when the risk level sets the severity.
