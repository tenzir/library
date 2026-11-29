---
title: Mark exhausted address pools as failures
type: change
authors:
  - zedoraps
created: 2026-11-29T00:47:59.389494Z
---

A DHCPDISCOVER that the server cannot answer because the network has no free leases now has `status_id` Failure.
