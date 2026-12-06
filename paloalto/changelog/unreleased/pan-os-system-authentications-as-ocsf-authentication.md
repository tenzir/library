---
title: PAN-OS System authentications as OCSF Authentication
type: change
authors:
  - zedoraps
created: 2026-11-29T11:40:50.099776Z
---

System records with the event ID `auth-success` or `auth-fail` that report the result of an authentication to the firewall, such as `failed authentication for user 'admin'`, become Authentication logons instead of Base Events:

- The event ID gives the status, and the reason of a failure becomes `status_detail`.
- The user and the source address come from the description.
- The firewall becomes the destination endpoint.
- Records with these event IDs that are no logon, such as an expired lockout timer or a Kerberos error detail, stay Base Events.
