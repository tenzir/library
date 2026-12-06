---
title: Cloudflare OCSF fields state only what Cloudflare logs
type: change
authors:
  - zedoraps
created: 2026-11-29T21:40:51.039087Z
---

`cloudflare::ocsf::normalize` now derives status and severity only from what a record states:

- HTTP Activity is a Success only for response codes 100–399 and a Failure for 400–599; other codes, such as 0, leave the status Unknown.
- Events have `severity_id` 0 (Unknown), because Logpush records state no severity.
- Fields that the mapping doesn't use, such as referrer parts next to a full referrer, stay in `unmapped`.
