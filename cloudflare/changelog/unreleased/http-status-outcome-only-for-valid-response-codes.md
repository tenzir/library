---
title: HTTP status outcome only for valid response codes
type: change
authors:
  - zedoraps
created: 2026-11-29T21:40:51.039087Z
---

HTTP Activity events are now a Success only for response codes 100–399 and a Failure for 400–599; other codes, such as 0, leave `status_id` Unknown.
