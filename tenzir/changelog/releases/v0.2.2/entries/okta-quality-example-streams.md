---
title: Continuous Okta ingestion in the OCSF quality example
type: bugfix
authors:
  - mavam
prs:
  - 287
created: 2026-12-02T08:10:03Z
---

The example that quarantines OCSF events with quality problems now streams the
Okta System Log with `okta::fetch` alone instead of inside `every 30s`. The
operator polls continuously and never finishes, so `every` never started a
second iteration.
