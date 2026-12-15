Rule updates now carry TruePattern's classification of the change as tags, so you can filter and route them by scope and impact.

## 🚀 Features

### Change scope and impact of rule updates as tags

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

*By @zedoraps in #302.*

### Scope and impact of the latest rule change on findings

`truepattern::enrich` now adds the scope and the impact of a rule's latest change to the `metadata.tags` of its findings, so you can route findings from recently changed rules:

```tql
{name: "last_rule_change_scope", value: "logic-fix"}
{name: "last_rule_change_impact", value: "high"}
```

- The tags describe the rule's latest change, which can be old. The time of that change is the `modified_time` of the finding's `osint` object.
- `truepattern::update_context` stores the tags in the catalog, so they appear after the next rule update.
- Findings from rules without structured change metadata get no such tags.

*By @zedoraps in #302.*
