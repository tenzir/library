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
  `sekoia::cases::fetch`, `sekoia::cti::fetch`, `sekoia::cti::lookup`, and
  `sekoia::ioc::sync`).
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

`sekoia::alerts::fetch` and `sekoia::cases::fetch` fetch alerts and cases from
the Sekoia Operations Center API across offset pages. Both operators require
exactly one JSON envelope per page, validate `items` and `total` (and
`has_more` on alerts), reconcile distinct UUIDs against `total` across the
entire window before emitting (so a validation failure emits zero records), and
reserve pagination, ordering, and envelope query parameters against overrides
in `params`.

Pipe fetched alerts or cases through `sekoia::ocsf::normalize` to map them to
OCSF 1.9.0 Detection Finding (`2004`) and Incident Finding (`2005`) events:

```tql
// Schedule example (not a durable checkpoint): 1m indexing lag plus 1m overlap
// on a 5m cadence.
every 5m {
  sekoia::alerts::fetch api_key=secret("SEKOIA_API_KEY"),
    since=now() - 7m,
    until=now() - 1m,
    cases=true
  sekoia::ocsf::normalize
  publish "sekoia-alerts"
}
```

### Window sizing and polling contract

Because `sekoia::alerts::fetch` and `sekoia::cases::fetch` buffer the entire
window in memory before emitting to reconcile distinct UUIDs against `total`,
lowering `limit` only changes HTTP request count—it does **not** bound window
memory. By contrast, `sekoia::cti::fetch` streams page by page (a later page
failure still fails the run, after earlier pages have already flowed).

- **Start small and measure**: start with roughly **5-minute alert windows**
  and **15-minute case windows**, targeting **around 1,000 fixture-sized
  records or fewer per run** until measured on your deployment. Shorten windows
  for bursts, large `stix=true` payloads, attached cases/assets, or low-memory
  nodes.
- **Use bounded overlapping windows**: pass `since` and a fixed `until`
  (optionally behind a small indexing lag), overlapping the lower bound with
  the previous completed window (as shown with `now() - 7m` to `now() - 1m` on
  a 5-minute cadence). When `since` is set and `until` is omitted, `until` is
  captured once at run start (`now()`) and reused on every page.
- **Checkpoint only after downstream delivery**: `every` is a schedule, not a
  durable checkpoint. If a window fails (for example due to a `total` shift or
  tied-timestamp overlap), retry the **same** `[since, until]` window and
  advance your durable checkpoint only after complete downstream delivery.
- **Deduplicate downstream**: upsert or deduplicate by tenant, `uuid`, and
  `updated_at` so overlapping windows and retries remain idempotent.
- **Backfills**: slice historical backfills into bounded `[since, until]`
  windows and set `max_items` (for example `max_items=2000`) to fail fast if a
  window is unexpectedly large instead of buffering an unbounded export.

Note that Sekoia's `GET /v1/sic/cases` endpoint returns at most the **first
50** asset UUIDs per listed case when `with_assets=true`; query
`GET /v1/sic/cases/{case_uuid}/assets` for the complete asset list. For cases without an identified assignee, `sekoia::ocsf::normalize` never
fabricates an ownership group: it preserves the case as an OCSF Base Event
(`0`) with its real native lifecycle status (`status_id: 99` and the source
status label, or `0` / `"Unknown"` when absent), native case identity,
remaining fields across the event and `unmapped`, and a structured reason in
`unmapped.ocsf_fallback` (`assignee_identity_unavailable`, `no_listed_assignee`,
or `assignment_unknown`). Query all cases across both classes with
`metadata.log_name == "v1/sic/cases"` and correlate by tenant plus
`metadata.original_event_uid`.

## Match Sekoia Intelligence at the edge

`sekoia::cti::fetch` walks a Sekoia Intelligence STIX 2.1 feed using cursor
pagination (`latest=false`), defaulting to Sekoia's main Intelligence Center
feed (`d6092c37-d8d7-45c3-8aff-c4dc26030608`). Pipe indicators through
`sekoia::ocsf::normalize` (OCSF 1.9.0 OSINT Inventory Info, class `5021`) and
`tenzir::osint::update_context` from the `tenzir` package to populate the
shared `ocsf-osint` lookup table:

```tql
every 1h {
  sekoia::cti::fetch api_key=secret("SEKOIA_API_KEY"),
    modified_after=now() - 24h
  sekoia::ocsf::normalize
  tenzir::osint::update_context
}
```

Seed the `ocsf-osint` lookup table with the full indicator window you intend to
cover before switching to a shorter `modified_after` lookback, and backfill
after outages longer than your lookback window. Declare the context in your
configuration and list `tenzir` as a dependency:

```yaml
# contexts/ocsf-osint.yaml
type: lookup-table
persist-interval: 5min
write-timeout: 30d
```

Match incoming OCSF network events locally with `tenzir::osint::enrich` (which
checks network source/destination IPs and DNS query hostnames), and optionally
call `sekoia::cti::lookup` inside `each` with `summarize` to attach available
related context (up to Sekoia's 100-object bundle limit) without dropping local
hits that have no remote bundle.

## Push external IOCs into Sekoia (additive sync)

`sekoia::ioc::sync` synchronizes a finite snapshot of active indicators of one
type (`ip`, `domain`, `url`, `email`, `md5`, `sha1`, `sha256`, `sha512`, or
`mac`) into a Sekoia IOC Collection in **additive-only** mode: it creates
missing indicators in batches of up to 100 and updates changed metadata, and
**never** issues `DELETE`. Revocation, expiry-driven retirement, and pruning
are planned for a later version once validated against a live Sekoia tenant.

Custom IOC collections require a supported Sekoia Defend plan and must be
linked to an enabled custom CTI rule to check new events and hunt over eligible
retained history. Always monitor per-row `action == "failed"` (not just process
exit status), re-list before manually retrying an ambiguous `POST`, and keep
in mind that `unchanged` means managed metadata matched—an indicator with a
future `valid_from` remains scheduled until that time. Supply only desired
active or scheduled inputs; omitting an indicator or upstream revocation does
not remove it in v0.3.0. Start with `dry_run=true` to preview planned actions:

```tql
every 6h {
  abusech::threatfox::fetch auth_key=secret("ABUSECH_AUTH_KEY"), days=1
  where ioc_type == "domain"
  sekoia::ioc::sync api_key=secret("SEKOIA_API_KEY"),
    collection="tenzir-threatfox-domains",
    community_uuid="00000000-0000-0000-0000-000000000001",
    type="domain",
    value=ioc,
    description=malware_printable?,
    dry_run=true
}
```
