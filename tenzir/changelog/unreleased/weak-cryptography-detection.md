---
title: Weak and non-PQC network cryptography detection
type: feature
authors:
  - mavam
created: 2026-12-10T19:45:00Z
---

The new operator `tenzir::detect::network::weak_cryptography` reports broken, deprecated, and quantum-vulnerable cryptography in OCSF TLS/DTLS, SSH, and Kerberos events and in Zeek `x509.log` certificates as OCSF Detection Findings:

- High: SSLv2/SSLv3, `NULL`, anonymous, `EXPORT`, `RC4`, and single-DES suites, SSHv1, Kerberos DES and RC4, and MD5 signatures.
- Medium: TLS 1.0/1.1, Triple DES, CBC, static key exchanges, SHA-1, and RSA keys below 2048 bits.
- Low and Informational: classical key exchanges, certificates, and SSH host keys, which `min_severity="low"` or `"informational"` adds for post-quantum migration. Hybrid post-quantum groups such as `X25519MLKEM768` stay clean.
- `allow_destinations` exempts IPs, hostnames, SNIs, and certificate names.

```tql
subscribe "ocsf"
tenzir::detect::network::weak_cryptography
deduplicate {
  dst: evidences[0].dst_endpoint?.ip?,
  sni: evidences[0].tls?.sni?,
  traits: finding_info.traits,
}, create_timeout=1d
publish "findings"
```
