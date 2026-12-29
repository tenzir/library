---
title: Change scope and impact of rule updates as tags
type: feature
authors:
  - zedoraps
prs:
  - 302
created: 2026-12-14T15:54:30.056818Z
---

`truepattern::ocsf::normalize` now adds TruePattern's classification of a rule update to `metadata.tags`, so you can notify your detection engineers about the rule updates that matter to them:

```tql
{name: "rule_change_scope", value: "coverage-extension"}
{name: "rule_change_impact", value: "high"}
```

For example, select the logic fixes, coverage extensions, and false-positive tunings with a high or critical impact and send them to a chat channel or a ticket queue:

```tql
truepattern::ocsf::normalize
scope = metadata.tags.where(tag => tag.name == "rule_change_scope").first().value?
impact = metadata.tags.where(tag => tag.name == "rule_change_impact").first().value?
where impact in ["high", "critical"]
where scope in ["logic-fix", "coverage-extension", "fp-tuning"]
```

The tags decide who hears about an update, not which rules run: keep feeding every rule version to your rule files.

- The values come from the structured change metadata that TruePattern publishes since December 2, 2026. Earlier updates and new rules get no tags.
- `osint.desc` stays the same.
- The summary of the change stays available as `unmapped.x_truepattern_change_summary`.
- The new example `update-sigma-rules-and-notify-important-changes.tql` is `update-sigma-rules.tql` with a notification added: the same walk that keeps the Sigma rule files current posts the logic fixes, coverage extensions, and false-positive tunings with a `high` or `critical` impact to a webhook, such as a chat channel.
