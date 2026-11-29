---
title: PAN-OS placeholder values stay out of OCSF fields
type: bugfix
authors:
  - zedoraps
created: 2026-11-29T11:46:30.096062Z
---

Values with which PAN-OS states that it has none stay in `unmapped` instead of filling an OCSF field:

- The applications `incomplete`, `insufficient-data`, and `not-applicable` no longer become `app_name`.
- The session end reasons `n/a` and `unknown` no longer become `status_detail`.
- The threat categories `unknown` and `N/A` no longer become a finding type.
