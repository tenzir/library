---
title: DNS server and transaction identity in Google UDM
type: bugfix
authors:
  - zedoraps
prs:
  - 306
created: 2026-12-23T09:52:59.305789Z
---

Google SecOps UDM conversions keep the DNS server hostname separate from the question name. A query for `www.example` sent to `ns1.example.net` keeps both names and its `transaction_id` across conversions.
