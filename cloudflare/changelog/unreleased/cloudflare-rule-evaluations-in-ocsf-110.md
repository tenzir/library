---
title: Cloudflare rule evaluations in OCSF 1.10
type: breaking
authors:
  - zedoraps
prs:
  - 307
created: 2026-12-23T09:57:42.290219Z
---

- **Audit queries** — `actor.app_name` → `actor.application.name`.
- **HTTP requests** — Keep `firewall_rule` for the primary decision. Read `additional_firewall_rules` for other matches and their outcomes.
