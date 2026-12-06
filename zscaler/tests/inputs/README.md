# Test inputs

All inputs are synthetic. They follow the NSS web log format with invented
values: documentation IP ranges (RFC 5737), `example.com` domains, and
made-up users, user agents, applications, and event IDs.

- `zscalernss-web.kv`: tab-separated key-value records, including values in
  doubled quotes and referrer URLs that end in dots.
- `zscalernss-web.json`: one record in an envelope with `sourcetype` and
  `event`, with percent-encoded location and department names.
