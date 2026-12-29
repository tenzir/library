---
title: Bearer tokens in okta::fetch
type: bugfix
authors:
  - mavam
prs:
  - 287
created: 2026-12-02T08:10:01Z
---

`okta::fetch` now accepts OAuth 2.0 access tokens via `bearer_token`.
Previously, passing `bearer_token` failed with `unsupported operation on a
secret`, so only `swss_token` worked.
