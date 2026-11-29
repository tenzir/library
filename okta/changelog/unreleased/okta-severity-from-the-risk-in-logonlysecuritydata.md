---
title: Okta severity from the risk in logOnlySecurityData
type: change
authors:
  - zedoraps
created: 2026-11-29T23:19:11.802549Z
---

Okta events without `debugData.risk` now take `severity_id` from the risk level in the JSON of `debugData.logOnlySecurityData`, such as `{"risk":{"level":"LOW"}}`, before falling back to the log severity. The JSON stays in `unmapped`.
