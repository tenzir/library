---
title: Codex tool permissions in OCSF 1.10
type: breaking
authors:
  - zedoraps
prs:
  - 307
created: 2026-12-23T09:57:48.573181Z
---

- **OTLP observation time** — `metadata.logged_time` → `metadata.received_time`. The first logger also records `metadata.loggers[0].received_time`.
- **MCP listings** — Use `activity_id` value `5` (List) for tool, resource and prompt listings.
- **Tool calls** — Use `ai_capability.name` and `ai_capability.transaction_uid` to identify the tool and invocation.
- **Permissions** — Read the approval decision from `ai_status.permission_result_id`. Use `status_id` for the execution result.
