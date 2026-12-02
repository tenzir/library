---
title: Interrupted sign-ins as CIM failures
type: bugfix
authors:
  - zedoraps
created: 2026-12-02T09:00:00.000000Z
---

Entra ID sign-ins that OCSF reports as `Interrupted`, such as those that wait for MFA, map to the CIM `action` and `result` `failure` instead of `interrupted`, which CIM does not define.
