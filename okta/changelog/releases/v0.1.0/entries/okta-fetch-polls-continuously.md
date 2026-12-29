---
title: Continuous polling with okta::fetch
type: bugfix
authors:
  - mavam
prs:
  - 287
created: 2026-12-02T08:10:00Z
---

`okta::fetch` now streams new System Log events indefinitely and waits between
requests instead of flooding the Okta API. Previously, the operator followed
Okta's `next` links without pause. Okta returns such a link with every page,
even an empty one, so the operator never finished and, once it caught up,
requested empty pages back to back until Okta rate-limited it.

The operator now waits `paginate_delay` between requests, 5 seconds by
default, and fetches up to 1000 events per request instead of 200. It runs
until you stop the pipeline, so use it on its own instead of inside `every`:

```tql
okta::fetch "example.okta.com", bearer_token=secret("OKTA_BEARER_TOKEN")
publish "okta"
```

Previously, a pipeline that wrapped the operator in `every 30s` ran only its
first iteration, because the operator never finished. Remove the `every`
around `okta::fetch` in your pipelines. When Okta rate-limits a request, the
operator retries it with a growing backoff of up to four minutes.
