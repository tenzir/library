---
title: Weak and non-PQC network cryptography detection
type: feature
authors:
  - mavam
created: 2026-12-10T19:45:00Z
---

The new operator `tenzir::detect::network::weak_cryptography` detects broken, deprecated, and (opt-in) quantum-vulnerable cryptographic algorithms in OCSF network events (TLS/DTLS across network classes, SSH Activity `4007`), Kerberos Authentication (`3002`), and Zeek `x509.log` certificate observations, emitting OCSF Detection Findings (`2004`):

- **Default (`min_severity="medium"`):** emits actionable classical alerts (`is_alert: true`) without flooding pipelines with non-PQC findings on standard TLS 1.2/1.3 or classical SSH traffic.
- **High** (`severity_id: 4`, `is_alert: true`): SSLv2/SSLv3, TLS `NULL`/anonymous/`EXPORT`/`RC4`/single-`DES`/`MD5`/`TLS_SHA256_SHA256`/`TLS_SHA384_SHA384`, `tls.key_length < 112`, SSHv1, SSH `none`/`arcfour*`/`hmac-md5*`/`diffie-hellman-group1-sha1`, Kerberos DES and RC4-HMAC (`algorithm_id` 1/7 or `rc4-*`), and X.509 MD5 signatures or RSA/DSA `< 1024`-bit keys.
- **Medium** (`severity_id: 3`, `is_alert: true`): TLS 1.0/1.1, DTLS 1.0, 3DES, CBC suites (IANA and OpenSSL), `CCM_8`/`CCM8`, static RSA/DH/ECDH/PSK without PFS, `DSS` suites, SHA-1 MACs/KEX/signatures, SSHv1.99, SSH CBC/`ssh-dss`/`ssh-rsa`, Kerberos TripleDES, and X.509 RSA `< 2048`-bit or DSA keys.
- **Low** (`severity_id: 2`, `is_alert: false`, opt-in via `min_severity="low"`): quantum-vulnerable key exchange exposed to Harvest-Now-Decrypt-Later (TLS 1.2/DTLS 1.2, TLS 1.3 with classical curves, classical SSH KEX), while passing PQC hybrid groups such as `X25519MLKEM768` and `mlkem768x25519-sha256`.
- **Informational** (`severity_id: 1`, `is_alert: false`, opt-in via `min_severity="informational"`): classical X.509 certificates and SSH host keys for NIST IR 8547 inventory.
- Supports `min_severity` (default `"medium"`) and `allow_destinations` for exempted hosts, SNIs, certificate CNs/SANs, or IPs.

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
