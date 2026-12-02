---
title: Unknown severity for CIM events without one
type: bugfix
authors:
  - zedoraps
created: 2026-12-02T11:28:43.629454Z
---

CIM events mapped to OCSF now get `severity_id` 0 (Unknown) instead of 1 (Informational) when the CIM event states no severity. A severity name outside the OCSF scale becomes Other with the name in `severity`, and an unknown numeric `severity_id` stays in `unmapped`.
