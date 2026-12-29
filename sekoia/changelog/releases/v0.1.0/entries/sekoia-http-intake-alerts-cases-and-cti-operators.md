---
title: Sekoia HTTP intake, alerts, cases, and CTI operators
type: feature
authors:
  - mavam
created: 2026-11-30T06:55:02.547413Z
---

The library now includes a `sekoia` package for integrating Tenzir pipelines with [Sekoia](https://www.sekoia.io/) over HTTPS and the Sekoia REST API:

- `sekoia::send` ships compact JSON events or raw log lines (`raw=<field>`) to Sekoia's `/jsons` HTTPS intake with `X-SEKOIAIO-INTAKE-KEY` authentication, gzip compression, Sekoia SDK event/batch byte limits, explicit `on_invalid` handling, and buffered retries:

  ```tql
  from_file "/var/log/suricata/eve-*.json", watch=10s {
    read_suricata
  }
  suricata::ocsf::normalize
  this = this.ocsf_derive() else this
  sekoia::send intake_key=secret("SEKOIA_OCSF_INTAKE_KEY")
  ```

- `sekoia::alerts::fetch` and `sekoia::cases::fetch` stream alerts and investigation cases across offset pages with time-window filtering, reserved pagination/envelope parameters, and strict envelope checks.
- `sekoia::cti::fetch` walks Sekoia Intelligence STIX 2.1 feeds via cursor pagination with loop and envelope guards, and `sekoia::cti::lookup` retrieves available STIX 2.1 threat context bundles on demand.
