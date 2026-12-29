---
title: Redact and encrypt OCSF events
type: feature
authors:
  - zedoraps
created: 2026-12-24T12:00:00Z
---

The new operator `tenzir::ocsf::redact` replaces users and IP addresses in the common places of an OCSF event, including `actor`, `process` and its parent, `device`, endpoints, `email`, `evidences`, `observables`, `message`, and `raw_data`:

```tql
accept_tcp "0.0.0.0:6514" {
  read_syslog raw_message=raw
}
where app_name in openssh::$app_names
openssh::ocsf::normalize
tenzir::ocsf::redact
to_splunk "https://splunk.example.com:8088", hec_token=secret("splunk-hec-token")
```

An event with `user.email_addr: "alice@example.com"` and the message `Login by alice@example.com` then reads `<email>` in both places. Choose how to replace values with `style`:

- `label`, the default, writes placeholders such as `<email>` and `<ip>`.
- `partial` keeps a hint, such as `a****@e****.com` and `192.168.1.x`.
- `hash` writes tokens such as `<email:95f693802cba>` and prefix-preserving IP addresses. Equal values get equal tokens within one pipeline run.

To redact only one kind of value, call `tenzir::ocsf::redact::users`, `::ips`, `::hosts`, or `::urls`. The last two run only when you call them.

If authorized people must recover the values later, use `tenzir::ocsf::encrypt` and `tenzir::ocsf::decrypt` with your own keys instead. They offer the same four operators for one kind of value. The package includes examples that need only one secret: they either derive the key for IP addresses from it or store that key encrypted with it.

Text fields such as `file.path`, `process.cmd_line`, `finding_info.title`, and `url.url_string` keep their content except for the sensitive values that they repeat from other fields, so `/home/alice/a.txt` becomes `/home/<user>/a.txt`. Resources that are named after an email address are redacted too.

Redaction is best effort. Values in rarely used or deeply nested fields stay visible, and so does everything in `unmapped`. The operators change texts only where they repeat a value from a structured field. Check your own events before you rely on the result, and drop `unmapped` if it can hold sensitive data. The package includes examples that redact, encrypt, and decrypt additional fields, such as the user in `unmapped` who opened an OpenSSH session.
