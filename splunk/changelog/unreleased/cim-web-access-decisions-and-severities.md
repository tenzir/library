---
title: CIM Web access decisions and severities
type: bugfix
authors:
  - zedoraps
created: 2026-12-05T14:14:52Z
---

CIM events map more faithfully to OCSF:

- Web access decisions, such as `access_grant` and `access_deny`, map to Web Resources Activity instead of the deprecated Web Resource Access Activity.
- OCSF web resource events without an HTTP request take the CIM `url_domain` and `dest` from the URL host.
- Events without a severity have `severity_id` Unknown instead of Informational.
