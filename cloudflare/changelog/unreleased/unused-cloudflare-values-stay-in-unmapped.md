---
title: Unused Cloudflare values stay in unmapped
type: change
authors:
  - zedoraps
created: 2026-12-04T19:40:37.035679Z
---

Source fields that the OCSF mapping does not use for an event, such as the referrer parts next to a full referrer, client details without a client IP, a TLS protocol of `none`, or the actor type of a record without a user, stay under `unmapped` instead of disappearing.
