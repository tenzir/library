---
title: Failure for DHCPv4-over-DHCPv6 queries without a DHCPv4 message
type: change
authors:
  - zedoraps
created: 2026-11-29T23:20:28.583944Z
---

A DHCPv6 `DHCPv4-query` missing the DHCPv4 Message option is now a Failure with the reason in `status_detail`, like a `Relay-forward` missing the Relay Message option.
