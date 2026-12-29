---
title: Scope and impact of the latest rule change on findings
type: feature
authors:
  - zedoraps
prs:
  - 302
created: 2026-12-15T08:45:22.271532Z
---

`truepattern::enrich` now adds the scope and the impact of a rule's latest change to the `metadata.tags` of its findings, so you can route findings from recently changed rules:

```tql
{name: "last_rule_change_scope", value: "logic-fix"}
{name: "last_rule_change_impact", value: "high"}
```

- The tags describe the rule's latest change, which can be old. The time of that change is the `modified_time` of the finding's `osint` object.
- `truepattern::update_context` stores the tags in the catalog, so they appear after the next rule update.
- Findings from rules without structured change metadata get no such tags.
