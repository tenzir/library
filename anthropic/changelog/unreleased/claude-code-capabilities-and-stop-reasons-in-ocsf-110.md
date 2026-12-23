---
title: Claude Code capabilities and stop reasons in OCSF 1.10
type: breaking
authors:
  - zedoraps
prs:
  - 307
created: 2026-12-23T09:57:40.626654Z
---

- **OTLP observation time** — `metadata.logged_time` → `metadata.received_time`. The first logger also records `metadata.loggers[0].received_time`.
- **MCP listings** — Use `activity_id` value `5` (List) for `ListMcpResourcesTool`.
- **Tool calls** — Use `ai_capability.name` and `ai_capability.transaction_uid` to identify the tool and invocation.
- **Permissions** — Read the approval decision from `ai_status.permission_result_id`. Use `status_id` for the execution result.
- **Completions** — Read the stop reason from `ai_status.stop_reason_id`. For other reasons (`99`), check `ai_status.stop_reason`.
