# Sekoia

[Sekoia](https://www.sekoia.io/) is a European security operations platform
combining Sekoia Defend (detection, alerting, and case management) with Sekoia
Intelligence (curated STIX 2.1 cyber threat intelligence). This package
connects Tenzir pipelines to Sekoia's HTTP intake and REST APIs.

## Configure credentials and regional URLs

Sekoia uses two distinct credentials:

- **Intake key** for shipping events to Sekoia Defend over HTTPS
  (`sekoia::send`). Create an intake under **Intakes** in Sekoia Defend and
  store its key in a managed secret such as `SEKOIA_INTAKE_KEY`.
- **Workspace API key** for the REST API (`sekoia::alerts::fetch`,
  `sekoia::cases::fetch`, `sekoia::cti::fetch`, and `sekoia::cti::lookup`).
  Create an API key under **Settings > Workspace > API Keys** with only the
  permissions each pipeline needs and store it in a managed secret such as
  `SEKOIA_API_KEY`.

All remote operators default to the **FRA1** region. Pass `url=...` for other
regions or self-hosted deployments. Sekoia's regions reference and API
quickstart disagree on the USA1 and SGP1 REST API hostnames, so confirm the
exact base URL for your workspace in those regions:

| Region | HTTP Intake `url` (`sekoia::send`) | REST API `url` |
| --- | --- | --- |
| FRA1 (default) | `https://intake.sekoia.io` | `https://api.sekoia.io` |
| FRA2 (OVH SecNumCloud infra) | `https://intake.fra2.sekoia.io/api/v1/intake-http` | `https://app.fra2.sekoia.io/api` |
| MCO1 | `https://intake.mco1.sekoia.io/api/v1/intake-http` | `https://app.mco1.sekoia.io/api` |
| UAE1 | `https://intake.uae1.sekoia.io/api/v1/intake-http` | `https://app.uae1.sekoia.io/api` |
| USA1 | `https://intake.usa1.sekoia.io/api/v1/intake-http` | Confirm with your workspace |
| SGP1 | `https://intake.sgp1.sekoia.io/api/v1/intake-http` | Confirm with your workspace |

## Ship events to Sekoia Defend

`sekoia::send` enforces Sekoia's event and payload byte budgets (250,000 bytes
per event and 9,437,184 bytes per encoded JSON batch by default, following
Sekoia's automation SDK), compresses request bodies with gzip, buffers bodies
for `429`/`5xx` retries, and posts arrays of strings to `<url>/jsons` with the
`X-SEKOIAIO-INTAKE-KEY` header.

By default (`raw=this`), `sekoia::send` serializes each incoming event as
compact JSON with null fields stripped. To forward raw log lines from a single
string field instead, pass `raw=<field>`. Missing or null values in a selected
`raw` field never fall back to serializing the whole record; `on_invalid`
controls whether missing raw fields and oversized events fail the pipeline
(`"error"`, default) or are discarded (`"drop"`).

```tql
from_file "/var/log/suricata/eve-*.json", watch=10s {
  read_suricata
}
suricata::ocsf::normalize
this = this.ocsf_derive() else this
sekoia::send intake_key=secret("SEKOIA_OCSF_INTAKE_KEY")
```

### Note on Sekoia's public OCSF intake format

Sekoia's HTTP intake accepts JSON arrays of serialized OCSF strings, and
Sekoia maintains a public [OCSF intake parser](https://github.com/SEKOIA-IO/intake-formats/tree/main/OCSF/ocsf)
that maps supported OCSF fields into ECS. Accepting JSON over HTTPS does not
by itself guarantee that every OCSF 1.9 class maps to the ECS fields your
rules expect:

- Sekoia's OCSF intake manifest declares OCSF **1.3**, whereas Tenzir library
  packages emit OCSF **1.9.0**.
- Calling `ocsf_derive()` populates enum sibling strings (`activity_name`,
  `class_name`) that Sekoia's parser reads for ECS `event.action`,
  `event.type`, and `ocsf.*`, but does not change parser-side classification
  (for example, Sekoia's public parser currently sets `event.kind: "alert"`
  only for legacy class `2001` and assigns `event.category: ["vulnerability"]`
  to Findings classes `2002`–`2006`).

Validate the resulting indexed ECS fields and detection rules on your Sekoia
tenant before routing production traffic through an OCSF intake.

## Pull alerts and cases

`sekoia::alerts::fetch` and `sekoia::cases::fetch` stream alerts and cases
from the Sekoia Operations Center API across offset pages. Both operators
require exactly one JSON envelope per page, validate `items`, `total`, and
`has_more` consistency, abort on overlapping UUIDs or unexpected page counts,
and reserve pagination, ordering, and envelope query parameters against
overrides in `params`.

```tql
every 5m {
  sekoia::alerts::fetch api_key=secret("SEKOIA_API_KEY"),
    since=now() - 6m,
    until=now() - 1m,
    cases=true
  publish "sekoia-alerts"
}
```

### Recommended polling contract

Sekoia's list endpoints use offset pagination without a documented snapshot
cursor or compound `(timestamp, uuid)` keyset, so treat multi-page exports as
best-effort under concurrent mutation:

- **Use bounded overlapping windows**: pass `since` and a fixed `until`
  (optionally lagged slightly behind `now()` for indexing latency), overlapping
  the lower bound with the previous completed window. When `since` is set and
  `until` is omitted, the operators capture `until = now()` once at run start
  and reuse it across all pages.
- **Retry the same window on failure**: because streaming can emit earlier
  pages before a later page fails (for example if `total` shifts or a tied
  timestamp causes an overlap), advance your durable checkpoint only after the
  entire window succeeds and retry the same `[since, until]` window on error.
- **Deduplicate downstream**: upsert or deduplicate by tenant, `uuid`, and
  `updated_at` so overlapping windows and retries remain idempotent.
- **Backfills**: walk small closed `[since, until]` windows from a known start
  date rather than running a single unbounded export.

Note that Sekoia's `GET /v1/sic/cases` endpoint returns at most the **first
50** asset UUIDs per listed case when `with_assets=true`; query
`GET /v1/sic/cases/{case_uuid}/assets` for the complete asset list.

## Consume Sekoia Intelligence feeds and context

`sekoia::cti::fetch` walks a Sekoia Intelligence STIX 2.1 feed using cursor
pagination (`latest=false`), defaulting to Sekoia's main Intelligence Center
feed (`d6092c37-d8d7-45c3-8aff-c4dc26030608`). Seed your downstream store
with the full indicator window you intend to cover before switching to a
shorter `modified_after` lookback, and backfill after outages longer than your
lookback window.

`sekoia::cti::lookup` queries `GET /v2/inthreat/indicators/context` on
demand for a single observable and emits matching STIX 2.1 context bundles
(up to Sekoia's API limit of related objects per bundle).
