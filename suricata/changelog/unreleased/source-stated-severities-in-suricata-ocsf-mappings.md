---
title: Source-stated severities in Suricata OCSF mappings
type: change
authors:
  - zedoraps
prs:
  - 272
created: 2026-11-29T21:59:18.827207Z
---

The Suricata OCSF mappings set `severity_id` only from a severity that Suricata states, and Unknown (0) otherwise:

- Alerts take the signature severity from the rule metadata when it is present: `Informational` becomes Informational, `Minor` Low, `Major` High, and `Critical` Critical. Otherwise, the alert priority applies as before. The value not used stays in `unmapped`.
- All other events have the severity Unknown instead of Informational, and Kerberos errors no longer become Low.
