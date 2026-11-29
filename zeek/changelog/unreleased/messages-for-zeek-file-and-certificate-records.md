---
title: Messages for Zeek file and certificate records
type: change
authors:
  - zedoraps
prs:
  - 271
created: 2026-11-27T16:12:37.649079Z
---

Zeek `files.log` and `x509.log` records map to OCSF Base Event with a `message` that describes the file or certificate, built from the values the record states:

```tql
message: "File invoice.pdf (application/pdf, 48213 bytes) seen in SMTP connection CMailSession1"
message: "File (application/zip, 90000 of 120000 bytes) seen in HTTP connection CHttpSession1"
message: "Certificate www.example.com issued by Example CA, valid until 2027-01-31"
```

All source fields, such as `fuid`, hashes, and endpoints, stay in `unmapped`.
