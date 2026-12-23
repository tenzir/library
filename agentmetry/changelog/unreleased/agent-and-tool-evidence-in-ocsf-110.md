---
title: Agent and tool evidence in OCSF 1.10
type: feature
authors:
  - zedoraps
prs:
  - 307
created: 2026-12-23T09:57:40.765344Z
---

- **Detections** — Read `evidences[].ai_agent.name` even when the event has no user. Linked events have `finding_info.related_events[].type_id` set to `1`.
- **Tool calls** — Use `ai_capability.name` and `ai_capability.transaction_uid` to identify the tool and invocation.
- **Permissions** — Use `ai_status.permission_result_id` for explicit approvals (`1`) and denials (`2`). Execution results remain separate.
