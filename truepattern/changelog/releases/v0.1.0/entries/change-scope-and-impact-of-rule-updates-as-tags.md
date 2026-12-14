---
title: Change scope and impact of rule updates as tags
type: feature
authors:
  - zedoraps
prs:
  - 302
created: 2026-12-14T15:54:30.056818Z
---

`truepattern::ocsf::normalize` now adds TruePattern's classification of a rule update to `metadata.tags`, so you can filter rule updates by what changed and how much it matters:

```tql
{name: "rule_change_scope", value: "coverage-extension"}
{name: "rule_change_impact", value: "high"}
```

- The values come from the structured change metadata that TruePattern publishes since December 2, 2026, and from the `Scope: … | Impact: …` description prefix for earlier updates.
- New rules get no tags.
- `osint.desc` and enriched findings stay the same.
- The change metadata that the tags cover no longer appears under `unmapped`.
- The new example `route-rule-changes.tql` writes the updates with a `high` or `critical` impact and a `logic-fix`, `coverage-extension`, or `fp-tuning` scope to NDJSON files.
