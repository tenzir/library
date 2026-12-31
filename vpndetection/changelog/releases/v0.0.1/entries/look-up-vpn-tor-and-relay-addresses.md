---
title: Look up VPN, Tor, and relay addresses
type: feature
authors:
  - UmanShahzad
created: 2026-12-28T20:27:32.125291Z
---

The new `vpndetection` package says if an IP address belongs to a VPN, Tor, or a privacy relay. Use `vpndetection::enrich` to add the answer to your events, such as sign-ins:

```tql
vpndetection::enrich src_endpoint.ip,
  api_key=secret("VPNDETECTION_API_KEY")
```

Use `vpndetection::check` to look up a single address.
