---
title: Outcomes for refused requests, releases, and incomplete relayed messages
type: change
authors:
  - zedoraps
created: 2026-11-29T21:29:03.794674Z
---

More DHCP Activity events now state their outcome in `status_id`:

- `DHCPREQUEST` with `wrong network.` or `unknown lease …` is a Failure.
- `DHCPRELEASE` is a Success when the server found the lease and a Failure when it did not.
- A DHCPv6 `Relay-forward` missing the Relay Message option is a Failure, with the reason in `status_detail`.
