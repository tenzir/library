---
title: Windows Kerberos token mapping operator
type: feature
authors:
  - zedoraps
prs:
  - 307
created: 2026-12-23T14:22:57.367178Z
---

Use `microsoft::windows::ocsf::kerberos_token` to map Kerberos details from
Windows Security events 4768, 4769 and 4771 into an authentication token.
The operator consumes the fields it maps from the first argument and
extends the token in the second.

```tql
from {
  EventData: {PreAuthType: "2", TicketEncryptionType: "0x12", SessionKeyEncryptionType: "0x17"},
  authentication_token: {},
}
microsoft::windows::ocsf::kerberos_token EventData, authentication_token
```
