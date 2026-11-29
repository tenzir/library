---
title: Masked credentials in Zeek OCSF mappings
type: feature
authors:
  - zedoraps
prs:
  - 271
created: 2026-11-29T00:36:13.179912Z
---

`zeek::ocsf::normalize` masks the plaintext credentials that Zeek logs, such as FTP, HTTP, and SOCKS passwords, LDAP simple binds, and SNMP communities, as `****`. With the new `credential_key` argument, a credential becomes `hmac:<hex>`, its HMAC-SHA256, so that events with the same credential correlate:

```tql
zeek::ocsf::normalize credential_key=secret("zeek-credential-key")
```

The HMAC is one-way, but whoever holds the key can test guesses, so keep the key in a secret. Zeek's own placeholders, such as `<hidden>`, and the default SNMP communities `public` and `private` stay as they are.
