---
title: CIM mappings follow the Windows changes
type: bugfix
authors:
  - zedoraps
prs:
  - 273
created: 2026-12-05T12:24:57Z
---

The CIM mappings follow the new Windows OCSF events:

- AppLocker decisions on executables reach the Endpoint Processes data model, and failed services map to the status `critical`.
- Scheduled job commands come from the first OCSF job action.
- Interrupted Entra ID sign-ins map to `failure`, which CIM defines.
- Unused fallback fields, such as `user` next to `user_name`, stay in `unmapped`.
