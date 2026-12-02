---
title: CIM Web access decisions as Web Resources Activity
type: change
authors:
  - zedoraps
created: 2026-12-02T11:23:52.577864Z
---

CIM Web events with the actions `access_grant`, `access_deny`, `access_revoke`, and `access_error` now map to Web Resources Activity (6001) instead of the deprecated Web Resource Access Activity (6004):

- `access_grant` is the activity Read with Allowed, and `access_deny` Read with Denied, Blocked, and Failure.
- `access_revoke` and `access_error` are Other with the CIM action as the name.
- The HTTP status code sets the outcome. OCSF events of class 6004 still map to CIM Web.
