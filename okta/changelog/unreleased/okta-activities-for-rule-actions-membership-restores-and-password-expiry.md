---
title: Okta activities for rule actions, membership restores, and password expiry
type: change
authors:
  - zedoraps
created: 2026-11-29T22:38:53.362592Z
---

Three Okta event types now get a fitting activity:

- `policy.rule.action.execute` is Other (99) with the event type as name instead of Enable.
- `application.user_membership.restore` is Resume (13) instead of Read.
- `user.lifecycle.password_mass_expiry` is Other (99) with the event type as name instead of Disable.
