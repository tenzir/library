---
title: DNS transfer enrichment and OCSF 1.10 detections
type: feature
authors:
  - zedoraps
prs:
  - 307
created: 2026-12-23T09:57:53.167103Z
---

OSINT enrichment now checks both DNS classes. Detection findings use OCSF `1.10.0`.

| DNS event | `class_uid` | Lookup field |
|---|---|---|
| Ordinary DNS | `4003` | `query.hostname` |
| Zone transfer | `4015` | `dns_zone` |

**Check Zeek thresholds.** Both network detectors below read `traffic.bytes_out`.
For Zeek TCP and UDP flows, this field now includes IP and transport headers.
Use `traffic.data_bytes_out` for payload-only queries.

| Detector | What to review |
|---|---|
| `beacon_cadence` | `max_size` and `max_size_dispersion` |
| `outbound_volume_burst` | `min_bytes_out` and endpoint network scopes |

The Okta quarantine example checks `group.name` on group events. It no longer
requires `user.name` for group memberships, which now carry a `users` list.
