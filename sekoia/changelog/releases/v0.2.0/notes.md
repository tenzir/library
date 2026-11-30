Adds OCSF 1.9.0 normalization for Sekoia Defend alerts, cases (with an honest Base Event fallback for cases without an identified assignee), and Sekoia Intelligence STIX 2.1 indicators.

## 🚀 Features

### OCSF 1.9 normalization for alerts, cases, and CTI indicators

The `sekoia` package now normalizes Sekoia Defend alerts, Sekoia Defend cases, and Sekoia Intelligence STIX 2.1 Indicators to OCSF 1.9.0 via `sekoia::ocsf::normalize` and `sekoia::ocsf::map`:

- Sekoia Defend alerts map to OCSF Detection Finding (`2004`, `ocsf.detection_finding`).

- Assigned Sekoia Defend cases with an identified owner map to OCSF Incident Finding (`2005`, `ocsf.incident_finding`). Cases without an identified owner fall back honestly to OCSF Base Event (`0`, `ocsf.base_event`) preserving their real native lifecycle status (`status_id: 99` with the source label), native identity, and a structured `unmapped.ocsf_fallback` reason (`assignee_identity_unavailable`, `no_listed_assignee`, or `assignment_unknown`) without fabricating ownership.

- Sekoia Intelligence STIX 2.1 Indicators map to OCSF OSINT Inventory Info (`5021`, `ocsf.osint_inventory_info`, via the `stix` package) for in-pipeline edge matching with `tenzir::osint::update_context` and `tenzir::osint::enrich`:

  ```tql
  sekoia::cti::fetch api_key=secret("SEKOIA_API_KEY"),
    modified_after=now() - 24h
  sekoia::ocsf::normalize
  tenzir::osint::update_context
  ```

*By @mavam.*
