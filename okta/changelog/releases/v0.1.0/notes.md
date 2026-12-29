The Okta package now streams the System Log continuously with okta::fetch, pacing its requests to stay within Okta's rate limits, and fetches fixed time ranges for backfills. It parses events with okta::read and maps them to OCSF 1.9.

## 💥 Breaking changes

### OCSF 1.9 normalization contract

Use `okta::ocsf::normalize` to normalize structured Okta System Log events to OCSF 1.9:

```tql
okta::ocsf::normalize
```

*By @mavam and @codex.*

### Okta System Log parser

Okta System Log parsing now starts with `okta::read`.

Use `okta::read` after any byte source, then map the normalized events to OCSF:

```tql
from_http "https://example.okta.com/api/v1/logs"
okta::read
okta::ocsf::normalize
```

Pipelines that used the removed `okta::clean` operator should switch to this parser-based flow.

*By @mavam and @codex in #147.*

## 🚀 Features

### Time ranges for okta::fetch

`okta::fetch` takes new `since` and `until` options. Use `since` to choose where polling starts, and add `until` to fetch a fixed time range, such as for a backfill. With `until`, the operator ends after the last page:

```tql
okta::fetch "example.okta.com",
  bearer_token=secret("OKTA_BEARER_TOKEN"),
  since=2026-11-01T00:00:00Z,
  until=2026-11-02T00:00:00Z
```

Without `since`, the operator starts 7 days before `until`, or 7 days ago when polling. Okta keeps events for 90 days. Use `paginate_delay` to change the time between requests, for example to catch up faster with a large backlog.

*By @mavam in #287.*

## 🔧 Changes

### Expanded OCSF 1.9 field coverage

Okta OCSF events now expose client device IDs, names, and OS versions on the client endpoint, including finding evidence. Existing endpoint identities are not overwritten, and unsupported Base Event device context remains in `unmapped`.

*By @mavam in #191.*

## 🐞 Bug fixes

### Bearer tokens in okta::fetch

`okta::fetch` now accepts OAuth 2.0 access tokens via `bearer_token`. Previously, passing `bearer_token` failed with `unsupported operation on a secret`, so only `swss_token` worked.

*By @mavam in #287.*

### Continuous polling with okta::fetch

`okta::fetch` now streams new System Log events indefinitely and waits between requests instead of flooding the Okta API. Previously, the operator followed Okta's `next` links without pause. Okta returns such a link with every page, even an empty one, so the operator never finished and, once it caught up, requested empty pages back to back until Okta rate-limited it.

The operator now waits `paginate_delay` between requests, 5 seconds by default, and fetches up to 1000 events per request instead of 200. It runs until you stop the pipeline, so use it on its own instead of inside `every`:

```tql
okta::fetch "example.okta.com", bearer_token=secret("OKTA_BEARER_TOKEN")
publish "okta"
```

Previously, a pipeline that wrapped the operator in `every 30s` ran only its first iteration, because the operator never finished. Remove the `every` around `okta::fetch` in your pipelines. When Okta rate-limits a request, the operator retries it with a growing backoff of up to four minutes.

*By @mavam in #287.*

### Okta normalization without deprecation warnings

Okta System Log normalization no longer emits `contains` deprecation warnings on recent Tenzir versions. Cloud provider and operating system classification remain unchanged.

*By @mavam in #190.*
