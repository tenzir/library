---
title: Masked credentials in Suricata OCSF mappings
type: feature
authors:
  - zedoraps
created: 2026-11-29T01:13:36.322115Z
---

`suricata::ocsf::normalize` masks the plaintext credentials that Suricata logs as `****`: FTP and POP3 passwords, POP3 `AUTH` responses, MQTT and PostgreSQL passwords, LDAP SASL credentials, SNMP communities except the defaults `public` and `private`, SIP session description keys, and HTTP `Authorization` and `Proxy-Authorization` headers, whose scheme stays. With the new `credential_key` argument, a credential becomes `hmac:<hex>`, its HMAC-SHA256, so that events with the same credential correlate:

```tql
suricata::ocsf::normalize credential_key=secret("suricata-credential-key")
```

The HMAC is one-way, but whoever holds the key can test guesses, so keep the key in a secret.
