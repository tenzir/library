---
title: Okta severity from the risk level and the log severity
type: bugfix
authors:
  - zedoraps
created: 2026-11-29T22:39:45.207589Z
---

Okta events now take `severity_id` from the risk level in `debugData.risk`, such as `{reasons=..., level=HIGH}`, which the mapping did not read before, and otherwise from the Okta `severity` with the shared syslog table (`DEBUG` and `INFO` are Informational, `WARN` Low, `ERROR` Medium). Without either, `severity_id` is 0 (Unknown) instead of 1. Base Events keep this value, and the risk text stays in `unmapped`.
