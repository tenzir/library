Rule updates now carry TruePattern's classification of the change as tags, so you can filter and route them by scope and impact.

## 🚀 Features

### Change scope and impact of rule updates as tags

`truepattern::ocsf::normalize` now adds TruePattern's classification of a rule update to `metadata.tags`, so you can notify your detection engineers about the rule updates that matter to them:

```tql
{name: "rule_change_scope", value: "coverage-extension"}
{name: "rule_change_impact", value: "high"}
```

For example, select the updates with a high or critical impact and send them to a chat channel or a ticket queue:

```tql
truepattern::ocsf::normalize
where metadata.tags?.map(tag =>
  tag.name == "rule_change_impact" and tag.value in ["high", "critical"]
).any()
```

The tags decide who hears about an update, not which rules run: keep feeding every rule version to your rule files.

- The values come from the structured change metadata that TruePattern publishes since December 2, 2026. Earlier updates and new rules get no tags.
- `osint.desc` and enriched findings stay the same.
- The change metadata that the tags cover no longer appears under `unmapped`.
- The new example `update-sigma-rules-and-notify-important-changes.tql` is `update-sigma-rules.tql` with a notification added: the same walk that keeps the Sigma rule files current posts the updates with a `high` or `critical` impact to a webhook, such as a chat channel.
- The example `route-new-rules.tql`, which exists since the first release, now polls with `every 1h` in place of a fixed `cron` time and no longer delivers a rule version twice.

*By @zedoraps in #302.*
