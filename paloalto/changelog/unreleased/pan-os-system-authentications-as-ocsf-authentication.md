---
title: PAN-OS System authentications as OCSF Authentication
type: change
authors:
  - zedoraps
created: 2026-11-29T11:40:50.099776Z
---

System records with the event ID `auth-success` or `auth-fail`, which PAN-OS writes when a user such as an administrator authenticates to the firewall, become Authentication logons instead of Base Events:

- The event ID gives the status, and the reason of a failure becomes `status_detail`.
- The user and the source address come from the description. A description in another wording keeps only the message.
- The firewall becomes the destination endpoint.
