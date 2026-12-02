---
title: Time ranges for okta::fetch
type: feature
authors:
  - mavam
prs:
  - 287
created: 2026-12-02T08:10:02Z
---

`okta::fetch` takes new `since` and `until` options. Use `since` to choose
where polling starts, and add `until` to fetch a fixed time range, such as for
a backfill. With `until`, the operator ends after the last page:

```tql
okta::fetch "example.okta.com",
  bearer_token=secret("OKTA_BEARER_TOKEN"),
  since=2026-11-01T00:00:00Z,
  until=2026-11-02T00:00:00Z
```

Without `since`, the operator starts 7 days before `until`, or 7 days ago when
polling. Okta keeps events for 90 days. Use `paginate_delay` to change the
time between requests, for example to catch up faster with a large backlog.
