# VPNDetection

[VPNDetection](https://vpndetection.io) says if an IP address belongs to a VPN,
Tor, or a privacy relay such as iCloud Private Relay, along with its country
and network. Add the answer to events that carry a client address, such as
sign-ins, or look up a single address during an investigation.

## Configure the API key

[Sign up](https://app.vpndetection.io/auth/signup) for a free key, which needs
no card, and store it in the managed secret `VPNDETECTION_API_KEY`. By using
the API you accept its [terms](https://vpndetection.io/terms). The
[privacy policy](https://vpndetection.io/privacy) says what happens to the
addresses you send.

## Enrich events

`vpndetection::enrich` looks up the address in a field and writes the answer to
`vpndetection`, or to the field you pass as `into`:

```tql
vpndetection::enrich src_endpoint.ip,
  api_key=secret("VPNDETECTION_API_KEY")
where vpndetection.is_vpn? == true or vpndetection.is_tor? == true
```

- The operator doesn't look up private addresses, and leaves the field `null`
  for them and for events without an address.
- Events can come out in a different order, because up to 10 lookups run at a
  time.
- When the API refuses a request, for example because of a wrong key or a
  spent quota, the event passes with the reason in `vpndetection.error`. When
  the API can't be reached at all, the pipeline stops with an error after two
  retries.

Each lookup counts against the quota of your key, so narrow a busy stream down
to the events that matter first. `examples/enrich-sign-ins.tql` looks up each
user's address once a day.

## Look up an address

`vpndetection::check` returns the answer as a single event:

```tql
vpndetection::check 185.220.101.1,
  api_key=secret("VPNDETECTION_API_KEY")
```

## Interpret the answer

- `is_vpn`, `is_tor`, and `is_relay` say what the address belongs to. Plenty of
  people use a VPN at work or at home, so treat the flags as context for a
  detection rather than as a verdict.
- `is_vpn` can be missing from an answer when you don't pass a key. Read a
  missing flag as unknown, not as `false`.
- `location` and `asn` hold the country and the network.
- A key on a paid plan also answers the name of the VPN provider, and whether
  the address belongs to a proxy or a hosting company.

The [API reference](https://docs.vpndetection.io) describes the whole answer.
